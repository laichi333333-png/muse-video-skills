---
name: voxcpm-voice
description: VoxCPM2 免费配音（声音设计/克隆/方言/情绪标签），跑 Colab 免费 T4。用户要配音、捏声音、克隆声音、方言配音、多语言配音时使用。
---

# VoxCPM2 免费配音

OpenBMB VoxCPM2：2B 参数、30 语言 + 9 种中文方言（四川/粤/吴/东北/河南/陕西/山东/天津/闽南）、原生 48kHz、Apache-2.0 可商用。官方仓库 https://github.com/OpenBMB/VoxCPM ，权重 `openbmb/VoxCPM2`（约 4.3GB，首次自动下载）。

## 路线（纯免费）
本地无独显时走 Colab 免费 T4（16GB，官方约需 8GB 显存）。只用 `--gpu T4`，绝不用 A100/H100 等付费加速器，不绑卡不充值。用完立即停机省额度。

## 流程（2026-12-29 实测通）
1. 开机：`~/workspace/colab/venv/bin/colab --auth=oauth2 new -s voxcpm --gpu T4`（实测开机约 4.5 分钟；exec 首次可能 kernel 启动超时，重试一次小脚本即可）
2. 执行生成脚本：`colab --auth=oauth2 exec -s voxcpm -f <脚本.py> --timeout 0`
   脚本内：`pip install voxcpm==2.0.3 soundfile`（约 35 秒）→ `VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)`（下权重+加载+warmup 约 206 秒）→ `model.generate(...)` 每段约 16-17 秒（6 秒音频）→ `sf.write(path, wav, model.tts_model.sample_rate)`
3. 下载：`colab --auth=oauth2 download -s voxcpm /content/xxx.wav <本地路径>`
4. 停机：`colab --auth=oauth2 stop -s voxcpm`，再 `sessions` 确认无残留。

总耗时参考：开机 4.5 分钟 + 装包/下权重/生成两段约 4.75 分钟 ≈ 10 分钟。批量配音时一次开机把所有台词生成完再停机，别一段一开机。

## 用法
- 声音设计（无参考音频）：音色描述放文本开头括号里，如 `(温柔御姐，略带气声，说话轻柔缓慢)台词…`、`(东北话，活泼女声，元气满满)台词…`。效果有随机性，重要台词生成 1-3 次挑一条。
- 情绪标签：台词中可加 `[laughing]` `[sigh]` `[Uhm]` `[Shh]` `[Surprise-wa]`（2026-12-29 东北话段带 `[laughing]` 生成成功，未报错；听感以实听为准）。
- 克隆：`model.generate(text=..., reference_wav_path="参考.wav")`，可叠加括号风格描述；参考音频只用本人或已授权素材，禁止冒充他人。AI 生成音频应标注。
- 参数：`cfg_value=2.0, inference_timesteps=10` 为官方默认档。
- 保存采样率必须用 `model.tts_model.sample_rate`（48000）。

## 实测记录（2026-12-29）
- 温柔御姐段 6.4 秒、东北话带笑声标签段 6.24 秒，均为 48kHz PCM WAV，非静音（RMS/峰值正常），已下载交付用户试听，听感满意度待用户确认。
- T4 不原生支持 bfloat16 编译，日志有 warning，不影响生成。
- 示例脚本：`scripts/gen_example.py`。
