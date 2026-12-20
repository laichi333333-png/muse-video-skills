# 用 apimodels.app 的 API 跑这些提示词（明细）

API 的边界规则（720p、画幅、4–20 秒、4,000 字符上限、`image_url` 与 `images` 二选一等）在 `README.zh-CN.md` 的「用 API 跑这些提示词」里；本文件只放计费细节、实测数字、成本横评和调用示例。价格、成功率、耗时等数字是整理方 apimodels.app（同时是该 API 平台）自己的说法，原文只说「近 30 天生产实测」，没有给出统计截止日期；引用或据此花钱前先到其官网核对现价与规则。

相关页面：[Muse Video 模型页](https://apimodels.app/zh/models/muse-video)（模型名 `muse-video`）· [API 文档](https://apimodels.app/zh/docs/muse-video) · [2,768 单深度实测评测](https://apimodels.app/zh/muse-video-review) · [4 图锁角色与口播提示词指南](https://apimodels.app/zh/muse-video-guide) · [百条成本横评 vs HappyWan & Kling 4.0](https://apimodels.app/zh/muse-video-vs-happywan-vs-kling-4) · [Creator MCP](https://apimodels.app/zh/mcp)（`https://api.apimodels.app/mcp`）。

## 计费与实测（$0.037/秒 · 2,768 单生产实测基准）

- **步进时长向上凑档红利**：底层输出固定落在 `5, 6, 8, 10, 15, 20` 秒档位，但严格按**请求秒数 × $0.037** 计费——传 `duration: 4` 仅扣 `$0.148` 却实得 `5.0 秒`（折合 **`$0.0296/实得秒`**）；传 `duration: 11` 仅扣 `$0.407` 实得 `15.0 秒`（折合 **`$0.0271/实得秒`**）。
- **近 30 天生产实测（2,768 单）**：**`94.5%` 成功出片率**（2,616 单成功），中位耗时 **`p50 = 116 秒`**，失败或审核拦截一律 **`$0.00`**（新注册赠送的 `$0.20` 体验金即可跑通一条 `$0.185` 的 5 秒有声视频）。

| 批量跑 100 条 10 秒 720p 有声视频账单对比 | 720p 每秒单价 | 100 条 × 10 秒总价 | 角色 / 关键帧能力 |
| --- | ---: | ---: | --- |
| **Meta Muse Video (`muse-video`)** | **`$0.037/秒`** | **`$37.00`** | 1 张首帧 或 1–4 张角色参考图（`$0` 附加费），比 Kling 4.0 省 **76.4%** |
| **阿里 HappyWan (`happywan`)** | `$0.09–$0.10/秒`（720P） | `$90.00–$100.00`（480P `$45–$50`） | 最多 70 素材参考 + 2–45 秒长镜头 + 1080P 视频编辑 |
| **可灵 Kling 4.0 (`kling-4.0`)** | `$0.157/秒`（720p） | `$157.00` | 最多 10 关键帧 + `@Subject` 角色卡 + 1080p |
| **Grok Video 1.5 Lite** | `$0.015/秒`（720p） | `$15.00`（480p `$10`） | 文本或 1 张首帧（超高速草稿抽卡） |

## 调用示例

上游仓库自带零依赖 Python 3 示例脚本 `starter/muse_video_quickstart.py`，但它不在本地安装里（2026-12-18 核对）；本地直接用 `curl` 调用：

```bash
curl -X POST https://api.apimodels.app/v1/video/generations \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "muse-video",
    "prompt": "<one prompt from this collection, up to 4,000 characters>",
    "duration": 10,
    "aspect_ratio": "9:16"
  }'
# 10 秒：$0.37。返回里有 taskId，轮询到 state 为 "completed"：
curl "https://api.apimodels.app/v1/video/generations?task_id=TASK_ID" \
  -H "Authorization: Bearer YOUR_API_KEY"
```

参考图模板的提示词，再加一个 `"images": ["https://example.com/reference-sheet.jpg"]`（1 到 4 张）；要首帧就改传 `"image_url"`。两者不能同时传。
