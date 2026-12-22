#!/usr/bin/env python3
"""漫剧分镜清单校验：字段、运镜、声线一致、关键帧文件齐全。

用法: python3 validate_shots.py shots.json [--base DIR]
退出码 0=通过，1=有错误（逐条打印）。
"""
import argparse
import json
import os
import sys

CAMERAS = {"zoom_in", "zoom_out", "pan_left", "pan_right", "static"}


def validate(data, base):
    errors, warnings = [], []
    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        return ["shots 必须是非空数组"], warnings
    voices = {}
    total = 0.0
    for i, s in enumerate(shots, 1):
        tag = f"镜{i}(id={s.get('id', '?')})"
        if s.get("id") != i:
            warnings.append(f"{tag}: id 应从 1 连续编号")
        img = s.get("image")
        if not img:
            errors.append(f"{tag}: 缺 image")
        elif not os.path.isfile(os.path.join(base, img)):
            errors.append(f"{tag}: 关键帧文件不存在 {img}")
        dur = s.get("duration")
        if not isinstance(dur, (int, float)) or dur <= 0:
            errors.append(f"{tag}: duration 必须是正数秒")
        else:
            total += dur
            if dur > 8:
                warnings.append(f"{tag}: 单镜 {dur}s 偏长，动态漫建议 2-5s")
        if s.get("camera", "static") not in CAMERAS:
            errors.append(f"{tag}: camera 只能是 {sorted(CAMERAS)}")
        speaker, voice = s.get("speaker"), s.get("voice")
        if speaker and voice:
            if speaker in voices and voices[speaker] != voice:
                errors.append(
                    f"{tag}: {speaker} 声线漂移 {voices[speaker]} -> {voice}")
            voices[speaker] = voice
        if s.get("line") and not s.get("subtitle"):
            warnings.append(f"{tag}: 有台词无字幕，确认是否故意")
        audio = s.get("audio")
        if audio and not os.path.isfile(os.path.join(base, audio)):
            errors.append(f"{tag}: 配音文件不存在 {audio}")
    print(f"共 {len(shots)} 镜，清单总时长约 {total:.1f}s，"
          f"角色声线 {voices or '未标注'}")
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shots")
    ap.add_argument("--base", default=None, help="素材目录，默认清单所在目录")
    a = ap.parse_args()
    with open(a.shots, encoding="utf-8") as f:
        data = json.load(f)
    base = a.base or os.path.dirname(os.path.abspath(a.shots))
    errors, warnings = validate(data, base)
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    if errors:
        print(f"校验不通过：{len(errors)} 个错误")
        return 1
    print("校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
