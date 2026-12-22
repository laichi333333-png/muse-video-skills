#!/usr/bin/env python3
"""漫剧本地组装：关键帧 + 运镜(推拉摇移) + 配音 + 烧字幕 + AI标识 -> 竖屏MP4。

只用本地 FFmpeg 与 Pillow，零 API、零额度。
用法:
  python3 assemble.py shots.json --out episode.mp4
  python3 assemble.py shots.json --out preview.mp4 --silent   # 无配音先验节奏
字幕用 Pillow 画成透明贴片叠加（不依赖 ffmpeg subtitles 滤镜/字体配置）。
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [  # CJK 优先，否则中文变豆腐块
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def find_font(size):
    for p in FONT_CANDIDATES:
        if os.path.isfile(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                pass
    return ImageFont.load_default()


def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=font) > max_w and cur:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def subtitle_png(text, w, h, path):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # AI 生成标识：左上角小字
    small = find_font(max(28, w // 36))
    d.rounded_rectangle([24, 24, 24 + d.textlength("AI 生成", font=small) + 28,
                         24 + small.size + 20], 12, fill=(0, 0, 0, 140))
    d.text((38, 34), "AI 生成", font=small, fill=(255, 255, 255, 235))
    if text:
        font = find_font(max(44, w // 14))
        lines = wrap(d, text, font, int(w * 0.88))
        lh = int(font.size * 1.25)
        y = h - 340 - lh * len(lines)  # 底部约320px避平台UI
        for line in lines:
            tw = d.textlength(line, font=font)
            x = (w - tw) / 2
            d.rounded_rectangle([x - 18, y - 14, x + tw + 18, y + lh + 12],
                                14, fill=(0, 0, 0, 150))
            d.text((x, y), line, font=font, fill=(255, 255, 255, 255))
            y += lh
    img.save(path)


def camera_filter(camera, frames, w, h):
    """zoompan 运镜。先放大到 2 倍再 zoompan，避免抖动。"""
    base = (f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,"
            f"crop={w*2}:{h*2}")
    z_step = 0.12 / max(frames, 1)
    if camera == "zoom_in":
        zp = f"zoompan=z='min(1+{z_step:.6f}*on,1.12)':d={frames}:s={w}x{h}:fps=FPS"
    elif camera == "zoom_out":
        zp = f"zoompan=z='max(1.12-{z_step:.6f}*on,1)':d={frames}:s={w}x{h}:fps=FPS"
    elif camera == "pan_left":
        zp = (f"zoompan=z=1.12:x='(iw-iw/zoom)*(1-on/{frames})':"
              f"y='(ih-ih/zoom)/2':d={frames}:s={w}x{h}:fps=FPS")
    elif camera == "pan_right":
        zp = (f"zoompan=z=1.12:x='(iw-iw/zoom)*on/{frames}':"
              f"y='(ih-ih/zoom)/2':d={frames}:s={w}x{h}:fps=FPS")
    else:  # static
        zp = f"zoompan=z=1:d={frames}:s={w}x{h}:fps=FPS"
    return base + "," + zp


def probe_duration(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path], text=True)
    return float(out.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots")
    ap.add_argument("--out", required=True)
    ap.add_argument("--silent", action="store_true", help="忽略配音，出无声画面版")
    a = ap.parse_args()

    with open(a.shots, encoding="utf-8") as f:
        data = json.load(f)
    base = os.path.dirname(os.path.abspath(a.shots))
    w, h, fps = data.get("width", 1080), data.get("height", 1920), data.get("fps", 30)
    shots = data["shots"]

    with tempfile.TemporaryDirectory(prefix="comic-drama-") as td:
        segments = []
        for i, s in enumerate(shots, 1):
            audio = None if a.silent else s.get("audio")
            if audio:
                dur = probe_duration(os.path.join(base, audio)) + 0.2
            else:
                dur = float(s.get("duration", 3.0))
            frames = max(1, round(dur * fps))
            sub = os.path.join(td, f"sub{i:03d}.png")
            subtitle_png(s.get("subtitle", ""), w, h, sub)
            vf = camera_filter(s.get("camera", "static"), frames, w, h)
            vf = vf.replace("FPS", str(fps))
            seg = os.path.join(td, f"seg{i:03d}.mp4")
            cmd = ["ffmpeg", "-y", "-v", "error",
                   "-loop", "1", "-i", os.path.join(base, s["image"]),
                   "-i", sub]
            if audio:
                cmd += ["-i", os.path.join(base, audio)]
            cmd += ["-filter_complex",
                    f"[0:v]{vf}[bg];[bg][1:v]overlay=0:0,format=yuv420p[v]",
                    "-map", "[v]"]
            if audio:
                cmd += ["-map", "2:a", "-c:a", "aac", "-af", "apad"]
            cmd += ["-t", f"{dur:.3f}", "-r", str(fps),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", seg]
            subprocess.run(cmd, check=True)
            segments.append(seg)
            print(f"镜{i}: {s.get('camera','static')} {dur:.1f}s")

        listfile = os.path.join(td, "list.txt")
        with open(listfile, "w", encoding="utf-8") as f:
            for seg in segments:
                f.write(f"file '{seg}'\n")
        # 有配音段与无配音段混排时 concat 重编码统一音轨
        has_audio = any((not a.silent) and s.get("audio") for s in shots)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
               "-i", listfile]
        if has_audio:
            cmd += ["-c:v", "copy", "-c:a", "aac"]
        else:
            cmd += ["-c:v", "copy", "-an"]
        cmd.append(a.out)
        subprocess.run(cmd, check=True)

    print(f"完成: {a.out} 时长 {probe_duration(a.out):.1f}s {w}x{h}@{fps}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
