---
name: comic-drama
description: |
  漫剧/动态漫制作总控：剧本→分镜清单校验→角色定妆锁定→一镜一关键帧→
  动态漫运镜（推拉摇移）→固定声线配音+烧字幕→本地组装→抽帧QA→发布包带AI标识。
  复用已装的 novel-outline/characters/art/script/staging/storyboard 与
  character-refs、video-creation、video-generation，不重复造轮子。
  纯免费路线：本地工具组装，文本/出图只走官方免费额度或本地开源模型；
  付费 API 只做可选且默认关。Use when asked to 做漫剧、动态漫、条漫视频、
  小说改漫剧、漫剧分镜成片。
metadata:
  version: "1.0.0"
  license: MIT
  origin: 自有整理改写。候选调研（2026-12-22）：mengxiujie/ManjuForge（MIT-0）、
    zenstory-ai/drama-skills（MIT）、snailzsh/manga-script-master（MIT）、
    HBAI-Ltd/Toonflow-app（MIT，已在技能仓库）均只作方向参考，未复制其文本或代码；
    lixiaoxiao9888-create/manju-laoli-skill 自述测试版二次整合、授权链不清，不收；
    文档为 CC BY-NC-SA 的不收（非商用与带货/变现冲突）。
---

# 漫剧制作（动态漫）

## 定位

漫剧不是真人短剧：画面是漫画关键帧，靠运镜、配音、字幕、音效和节奏
把静态图推成视频。成本大头在关键帧一致性，不在视频生成额度——所以
默认不烧视频生成额度，一镜一张关键帧 + 本地运镜组装就能出片；
只有用户点名要动态镜头时，才把个别镜头送视频生成（见 video-generation）。

## 流水线（每步有产物、有校验，不过不进下一步）

1. **剧本**：用 novel-outline 定分集与钩子，novel-script 落场次节拍与台词。
   单集先定：时长目标（默认 60–90 秒竖屏）、集尾悬念、爽点位置。
2. **分镜清单校验**：novel-storyboard 出段/镜结构后，先跑
   `scripts/validate_shots.py shots.json`。清单字段见下；校验不过先改清单，
   不要带着缺字段去出图。
3. **角色定妆锁定**：novel-characters 出角色卡，character-refs 出锚点图；
   每角色锁死：发型发色、服装、标志物、固定声线（Kokoro 音色名）。
   跨集只改状态（伤势/换装要在清单里显式写），不改身份锚点。
   场景与道具用 novel-art 的一致性锚点，站位用 novel-staging。
4. **一镜一关键帧**：每镜一张 9:16 关键帧，提示词带角色锚点 + 场景锚点 +
   景别 + 情绪；图内禁止生成字幕、花字、水印、平台 UI（后期本地烧）。
   出图路线只走免费：当前会话出图、官方免费额度、或本地开源模型
   （见 `references/free-token-routes.md`）。关键帧文件按镜号命名
   `shot01.png`…，与清单一一对应，缺图校验会报。
5. **动态漫运镜**：每镜在清单里写运镜，组装脚本执行：
   `zoom_in` 缓推（情绪/悬念）、`zoom_out` 缓拉（交代环境）、
   `pan_left`/`pan_right` 横摇（视线引导）、`static` 定格（爆点停顿）。
   运镜幅度克制，推拉总量不超过约 12%，避免画面糊和眩晕。
6. **固定声线配音 + 烧字幕**：每角色一个固定 Kokoro 音色逐句生成 WAV
   （video-creation 的本地工具栈），按音频实际时长排时间轴；
   字幕大字烧在下三分之一，底部约 320px 避平台 UI；同时保留独立 SRT。
   BGM 用 music-production 原创生成或已有授权素材，压在人声下方。
7. **本地组装**：`scripts/assemble.py shots.json --out episode.mp4`
   用 FFmpeg 把关键帧+运镜+配音+字幕组装成 1080×1920、30fps、H.264+AAC。
   无配音文件时可用 `--silent` 先出画面版验节奏（交付须注明无声）。
8. **抽帧 QA**：组装后按 video-generation 的质检法抽帧看：角色是否漂移、
   字幕是否挡脸/出界、运镜是否过猛、首尾帧是否黑帧；ffprobe 核时长、
   分辨率、音轨。QA 不过只重做问题镜，不整集重跑。
9. **发布包**：成片（烧字幕版）+ SRT + 分镜清单 + 封面帧；
   画面角落带「AI 生成」标识，发布文案同步标注 AI 生成，
   不冒充真人实拍、不冒充原著/真人肖像授权。

## 分镜清单格式（shots.json）

```json
{
  "title": "集名",
  "width": 1080, "height": 1920, "fps": 30,
  "shots": [
    {"id": 1, "image": "shot01.png", "duration": 3.0,
     "camera": "zoom_in", "speaker": "女主", "voice": "zf_001",
     "line": "台词或旁白", "subtitle": "烧录字幕（可与台词同）",
     "audio": "shot01.wav"}
  ]
}
```

- `duration` 秒，单镜建议 2–5 秒；有 `audio` 时以音频时长为准并留 0.2 秒尾。
- `camera` 只允许 zoom_in / zoom_out / pan_left / pan_right / static。
- 同一 `speaker` 全集 `voice` 必须一致（校验会查声线漂移）。
- 示例见 `examples/shots.example.json`。

## 免费 token 红线

只接合规三条，细节与核查日期见 `references/free-token-routes.md`：

1. **本地开源**：Ollama 跑文本、ComfyUI 出图（本机无 GPU 时只作可选，
   默认走程序化组装，不假装本地出图可用）；模型权重各自看许可证。
2. **官方免费额度**：Groq Free plan、Gemini API free tier 等，
   用自己的账号、官方入口、守限额；限额按组织/项目计，多 key 不叠加。
3. **当前会话额度**：剧本/分镜/提示词直接在会话里产出，零 key。

明确排除：盗 Key、刷额度、多账号薅羊毛、共享/泄露的 token、绕限额的
代理池。付费 API（Seedance、GPT Image、MiniMax 等）只在用户点名并确认
花费后才用，默认关；不绑卡、不充值、不自动续费。

## 与已有技能的分工

| 阶段 | 用谁 |
|---|---|
| 大纲/角色/美术/剧本/站位/分镜 | novel-outline、novel-characters、novel-art、novel-script、novel-staging、novel-storyboard |
| 角色定妆图 | character-refs |
| 配音/字幕/本地合成细节 | video-creation |
| 个别动态镜头与成片质检 | video-generation |
| 原创 BGM | music-production |
| 全流程应用（可选，自选模型） | toonflow-app（技能仓库内，付费模型默认不配 key） |
| 漫剧总控、清单校验、运镜组装、发布包 | 本技能 |

## 交付前自检

- [ ] validate_shots.py 通过（字段、运镜、声线一致、图文件齐）
- [ ] 成片 ffprobe：1080×1920、30fps、有音轨（或注明无声版）、时长合目标
- [ ] 抽帧看过：无黑帧、字幕不挡脸、角色不漂移、AI 标识在画面内
- [ ] 发布包齐：成片 + SRT + shots.json + 封面帧
- [ ] 没用任何付费/盗用额度；用了官方免费额度的注明哪家、剩余额度口径
