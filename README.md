# Muse 视频制作技能集

一套给 Muse（Meta 个人 AI 助手）用的免费技能，面向**竖屏短剧和带货视频**制作：从分镜、锁脸生成、质检，到数字人口播、UGC 带货、原创配乐。全部纯免费路线，不绑卡、不充值、不接付费 API。

## 技能列表

| 技能 | 用途 | 来源与许可证 |
|---|---|---|
| [video-creation](skills/video-creation/) | 短剧/带货制作总流程：本地免费工具栈、锁脸分段法、数字人口播、UGC 带货、Video 2 长段导演写法 | 自有整理；方法思路参考多个公开项目并全部改写（见技能内注明），MIT |
| [video-generation](skills/video-generation/) | AI 视频分段生成与质检：抽帧、参考对比、音频质检、失败段修复 | ss1111119/muse-video-generation v2.1.2，MIT（保留原 LICENSE 与 SOURCES.md），本地适配为竖屏 9:16 |
| [music-production](skills/music-production/) | 原创配乐：写谱、采样音色渲染、混音母带，输出 WAV/FLAC/MP3+MIDI+分轨 | owoevan-dev/music-skill，MIT（三个插件宿主脚本 GPL-3.0-or-later，见 LICENSES/） |

## 安装方法

把 `skills/` 下的技能目录复制到你的 Muse 自定义技能目录（`~/workspace/custom-skills/`），或在对话里把仓库链接发给 Muse 让它安装。

- video-creation 依赖本地工具栈：FFmpeg、MoviePy、Kokoro TTS（kokoro-onnx）、faster-whisper、Pillow。注意 Kokoro 的传递依赖含 GPL 组件（espeak-ng），仅本地使用，不要打包再分发。
- music-production 首次运行会下载音色库（完整版约 3.6GB 下载、占约 12GB；也有精简版），需要系统装 FluidSynth 和 FFmpeg。音色库多为 CC0/可商用，默认 GM 库 MIT；Surge XT 为 GPL 独立程序（不影响你做的音乐）。
- video-generation 的质检脚本只用本地 Python + FFmpeg，无网络、无凭据。

## 使用

装好后直接对 Muse 说需求即可，例如：

- “按锁脸分段法做一条 20 秒竖屏短剧”
- “用 UGC 带货流程给这个产品写脚本并出片”
- “给这条视频按情节节奏生成一首专属 BGM”

## 许可证说明

- 本仓库自有内容（video-creation 及各 README）以 MIT 发布。
- video-generation、music-production 保留各自原作者的 MIT 许可证文件，版权归原作者。
- music-production 内三个插件宿主脚本为 GPL-3.0-or-later，许可证文本在 `skills/music-production/LICENSES/`。
- 无许可证项目的方法只以自有改写形式收录，未复制原文。

## 新增技能（2026-12-20）

| 技能 | 用途 | 来源与许可证 |
|---|---|---|
| [rea-video](skills/rea-video/) | 拆爆款视频：逐镜头拆解、复刻方案、抽帧对比 | JuneYaooo/rea-video，Apache-2.0；离线免费模式无需 key，付费视觉模型增强跳过 |
| [novel-outline](skills/novel-outline/) 等 7 个 | 小说→短剧前期：大纲、角色、美术、剧本、站位、分镜、角色参考图 | eternityspring/shuohao-skills，Apache-2.0；character-refs 付费出图选项禁用，只走免费路线 |
| [lumreels](skills/lumreels/) | 文本转 9:16 竖屏视频（模板化） | lumtekvn/lumreels，MIT；manual/agent 免费模式，付费 LLM API 跳过；配音英/越语 |
| [toonflow-app](skills/toonflow-app/) | 短剧/漫剧全流程应用（Bun monorepo） | HBAI-Ltd/Toonflow-app，MIT；模型/API 付费部分跳过，不配 key |
| [product-story](skills/product-story/) | 剧情带货编剧：给商品挖品牌真事/借暖新闻，写选题、故事线、完整剧本，把情绪接到试用和下单 | 37800556-boop/product-story-skill，MIT（保留 LICENSE 与出处）；本地加合规护栏：虚构标注、不冒充品牌真事、功效销量核实、艺术加工说明 |
| [muse-video-replica](skills/muse-video-replica/) | 参考视频复刻：ffprobe 量数、10% 网格读构图、微生理/强动词双档提示词、成片跑偏定向返工 | Jasper1277/muse-video-replica，MIT（保留 LICENSE 与出处，方法整理自 Eric @LiEvancool 公开文章）；纯文本无脚本无 key，本地 ffmpeg/ffprobe 即可；仅自有/已授权素材 |

安装：rea-video 需 Python 3.10+ 与 opencv-python-headless、PyYAML；lumreels 需 Node >=22，`npm install` 后 `node cli.mjs --help`；toonflow-app 需 Bun，`bun install` 后 `bun run dev`；shuohao 7 技能、product-story 与 muse-video-replica 复制到 custom-skills 即可（后两者纯文本，无依赖、无 key）。用法示例：“给这个产品找个故事，写一条 60 秒剧情带货故事线”；“把这条参考视频拆成 Muse 复刻提示词，做同款”。

## 新增技能（2026-12-22）

| 技能 | 用途 | 来源与许可证 |
|---|---|---|
| [comic-drama](skills/comic-drama/) | 漫剧/动态漫总控：剧本→分镜清单校验→角色定妆锁定→一镜一关键帧→动态漫运镜→固定声线配音+烧字幕→本地组装→抽帧QA→发布包带AI标识 | 自有整理改写，MIT；候选调研 mengxiujie/ManjuForge（MIT-0）、zenstory-ai/drama-skills（MIT）等只作方向参考，未复制文本/代码；免费 token 只接官方免费额度（Groq/Gemini）与本地开源（Ollama/ComfyUI），盗Key/刷额度/多账号排除，付费 API 默认关 |

安装：comic-drama 复制到 custom-skills 即可，脚本需 Python 3 + Pillow + FFmpeg（`scripts/validate_shots.py` 校验分镜清单，`scripts/assemble.py` 本地组装竖屏成片）。用法示例：“把这个故事做成一集 60 秒竖屏漫剧”。

## 一起优化

欢迎一起用、一起改：发现问题或有更好的提示词/流程，提 Issue 说清场景和期望；改代码提 Pull Request，小步提交、注明改了哪个技能。原则：保持纯免费路线（不绑卡、不充值、付费 API 只做可选且默认关）、保留原作者许可证与出处、隐私信息（账号、token、个人素材）不进仓库。

## 新增技能（2026-12-28）

| 技能 | 用途 | 来源与许可证 |
|---|---|---|
| [video-code-studio](skills/video-code-studio/) | 爆款视频逆向拆解：镜头切分、逐镜三联帧、波形/BPM、主色调、DOSSIER 拆片档案与 6 语言 viewer.html 报告，配合视觉复核反推提示词；纯代码出片 SOP | zhenbai123/GPT-code-video-skills，MIT（保留 LICENSE 与出处）；零依赖 Python 标准库+本地 FFmpeg，skill_finder 的 GitHub 实时检索为可选联网功能，付费 API 无、默认不联网 |

安装：复制到 custom-skills 即可，需 Python 3 + FFmpeg/ffprobe。用法示例：“把这条参考视频拆成逐镜档案并反推提示词”。

## 新增技能（2026-12-29）

| 技能 | 用途 | 来源与许可证 |
|---|---|---|
| [voxcpm-voice](skills/voxcpm-voice/) | VoxCPM2 免费配音：文字捏声音、声音克隆、30语言+9方言、情绪标签，48kHz输出；Colab免费T4实测流程 | OpenBMB/VoxCPM，Apache-2.0可商用（权重openbmb/VoxCPM2）；只用免费T4，不绑卡不付费，克隆只用本人/已授权素材 |

安装：复制到 custom-skills 即可，需 Colab CLI 已授权（或本地8GB+显存）。用法示例：“用温柔御姐声给这段台词配音”。
