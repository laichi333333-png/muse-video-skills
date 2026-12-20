---
name: muse-video-prompt-skill
version: 15.0.0-gravity-anchor
author: Ayanlin1688
source: https://github.com/Ayanlin1688/muse-Tiktok-Skill
license: MIT (attribution required — retain copyright notice and source)
description: |
  Muse 内置视频（Muse Video）全类目电商带货提示词工厂 · v15.0 重力锚定 + 美区合规双底线版。
  只产「可直接粘贴的爆款提示词脚本」，生成由用户自己的工具完成。
  核心能力：
  ① 重力锚定硬锁（Gravity Anchor Lock）：每一帧产品都必须能被看出「被什么托住」，6 种合法支撑方式之一；根治产品灵异悬空、飘在半空、半透明叠加。
  ② 接触面证据锁（Contact Evidence）：接触处必须有柔和接触阴影 + 环境面连续 + 贴合边缘遮挡交界，根治悬浮贴纸感。
  ③ 深度层序锁（Depth Order）：明确人物与产品前后关系，产品平面绝不切过人体手臂，根治半透明穿模。
  ④ 尺度守恒锁（Scale Constancy）：产品相对人物有固定高度基准，全片不缩放不突变。
  ⑤ TikTok Shop 美区 2026-12 合规架构内置（CHR/PPS 双轨）：四条一票否决红线（-30 未成年、-8 Mismatch、-8 假贴纸、-8~24 绝对化）+ 正向白名单 + 12 项 Pre-Flight 自检。
  ⑥ 成人主导硬锁（Adult Presenter）：主角强制 25–42 岁美国成年人；儿童仅软焦背景被动出现，不直视镜头、不出声、不推销、占比<20%。
  ⑦ 客观度量与防夸张清洗：禁用 oversized / extra-large / giant / huge / massive，改人体家居比例锚点。
  ⑧ 纯净原片与小黄车安全区：全片无字幕无假价签无倒计时，右下角强制留白。
  ⑨ 品牌商标中性化：车标数码 Logo 一律替换为 an American pickup truck / a standard smartphone。
  ⑩ 多图主从消歧（2–4张图）+ 视图锁定与运镜（V-Hero / V-Orbit / V-Push）+ 剧情节奏（0-3s钩子 / 3-7s实证 / 7-10s收束）。
  ⑪ 20s/30s 多段拼接全状态遗传链：段落开头强制继承，产品人物前后绝不二次三次改变。
  ⑫ 双锁一致性契约 + 三层动作安全分级 + iPhone bt709 实拍蒸馏光学。
  ⑬ 37 项交付闸门（含 A–G 七组）+ 确定性校验脚本 bin/validate_ecommerce_prompt.py（含量化重力与合规扫描）。
  Use when asked to Muse提示词、电商带货提示词、全类目实拍脚本、Muse电商、TikTok Shop 美区合规、产品悬空修复、多模态参考生视频、产品一致性、人物一致性、换品类提示词、Muse防违规、Muse带货脚本。
---

# Muse 提示词工厂 · v15.0 重力锚定 + 美区合规双底线版

## 定位
只产**电商带货提示词**。核心目标六件事：**产品不悬空、美区不扣分、产品 1:1 一致、人物全程一致、20s/30s 拼接不崩、画面真机实拍有剧情**。

生成、剪辑、拼接由用户自己的工具完成，本 skill 不碰。

---

## 十八写死铁律（全类目 100% 强制）

### 第一组 · 重力与物理真实性（全类目第一底线）

1. **重力锚定硬锁（Gravity Anchor Lock）★★★**
   - 每一帧产品都必须能被看出「被什么托住」。6 种合法支撑：五指稳握 / 台面静置 / 墙面平贴 / 钩钉悬挂 / 金属磁吸 / 地面直立。
   - 必须写 `Support Lock:` 明确支撑方式，禁止模糊表述。
2. **接触面证据锁（Contact Evidence Lock）**
   - 接触处必须有：柔和接触阴影 + 环境面在四周连续 + 贴合边缘的遮挡交界。产品绝不被画成半透明叠加图层。
3. **深度层序锁（Depth Order Lock）**
   - 明确人物在产品前方或后方，产品平面绝不切过人体、手臂、手掌。杜绝半透明穿模与幽灵叠加。
4. **尺度守恒锁（Scale Constancy Lock）**
   - 产品相对人物有固定高度基准（齐肩 / 齐膝 / 齐腰），全片不缩放、不突变。
5. **单实例排他锁（Single-Instance Exclusivity）**
   - 全片仅此一件物理实体，严禁复制第二份、重复壁纸图案、镜像副本。

### 第二组 · 美区合规（TikTok Shop US 2026-12）

6. **成人主导硬锁（Adult Presenter Lock）★★★ 美区第一优先**
   - 主角必须声明 `25-42 year old American adult creator`，由其主导全部演示与台词。
7. **未成年人被动约束（Minor Passive Lock）★★★ -30 分红线**
   - 儿童仅可软焦背景出现：`never looking at the lens, never speaking, never presenting, under twenty percent of frame time`。配音 100% 成人。
8. **客观度量与防夸张清洗（Size & Claim Purge）★★★ -8 分红线**
   - 禁用 `oversized / extra-large / giant / huge / massive / jumbo`，改 `comfortable lap scale / standard tabletop footprint / forearm length`。
9. **纯净原片与小黄车安全区（Clean Footage Lock）★★★ -8 分红线**
   - 全片无字幕、无假价签、无倒计时贴纸；右下角强制留白给 orange basket。
10. **品牌商标中性化（Brand Neutralization）★★★ -8~16 分红线**
    - 严禁 Tesla / Ford / Toyota / BMW / Mercedes / Apple / Samsung Logo，改中性描述。
11. **绝对化宣称清零（Zero Absolute Claims）**
    - 禁 `100% / unbreakable / indestructible / cures / guaranteed / forever / cheapest / factory bankrupt`，全改主观体验句式。

### 第三组 · 产品与人物一致性

12. **多图主从消歧法则（2–4 张图）**
    - `@Image1` 为 100% 成品 3D 几何唯一基准；辅助图仅补充表面细节，绝不可拆散主图。
13. **3D 装配密度与轮廓锁（Assembly Density Lock）**
    - 组装/多层产品锁死层叠零缝隙、完全包覆隐藏立柱、实心饱满轮廓。
14. **唯一就绪定态法则（Ready-Stance - Zero Articulation）**
    - 产品开场即就绪工况，人动产品不动，严禁空中机械形变。
15. **跨分镜单实例守恒与跨场景人物绝对身份证**
    - 多机位切换同一物理实体；人物脸型、发饰、衣着跨场景冻结复用。
16. **多段拼接全状态遗传链（Multi-Segment Inheritance）**
    - 20s（2×10s）/ 30s（3×10s）后续段强制继承声明，L2 主体锁逐字复用。

### 第四组 · 镜头、剧情与光学

17. **视图锁定 + 运镜 + 剧情节奏**
    - V-Hero 45° 侧景 / V-Orbit 低仰慢摇 / V-Push 平滑推轨，严禁轴向透视；
    - 0–3s 黄金钩子 + 3–7s 单一物理实证 + 7–10s 生活化收束。
18. **iPhone 实拍蒸馏光学 + 三层动作安全 + 双平台语种硬隔离**
    - iPhone 17 Pro Max / bt709 / 自然过曝 / 动态微糊；`exactly two natural human hands, one left and one right`；美区纯英文、抖音纯中文，严禁串台。

---

## 美区合规架构速查（2026-12 执行标准）

> 完整细则见 `references/tiktok-us-compliance-2026-12.md`（唯一法定基准）。

### 双轨风控
- **CHR 创作者健康分**：0–1000（新号 200 起）。90 天重置，但 90 天内同类违规 6 次 → 永久封号。
- **PPS 达人推广分**：0.0–5.0 每日更新。跌破 3.0 强制移出大促、限制挂车。

### 四条一票否决
| 红线 | 处罚 | 防御 |
|---|---|---|
| 未成年人商业行为 | **-30 分** + 封提现 60 天 | 成人主导 + 儿童软焦背景 + 成人配音 |
| 商品推广不一致 | -8 分 + 封提现 60 天 | 零数字尺寸 + 单一挂车 + 比例锚点 |
| 欺诈性 AI 合成 | 限流 / -8 分 | Clean Footage + 小黄车留白 |
| 绝对化功效 | -8~24 分 | 主观体验句式 |

### 正向白名单（母婴/玩具/童装唯一合规结构）
**成人主导 + 儿童被动试用**：成人前景手持讲解，儿童背景自然玩耍不直视镜头不出声，配音 100% 成人，儿童单独画面 ≤20%。

---

## 唯一交付物：四块标准结构

1. **一句话说明**：平台 / 品类档位（T1–T5）/ 画幅 9:16 / 时长 / 语言
2. **重力 + 合规 + 一致性锁表**：支撑方式 + 接触证据 + 深度层序 + 尺度基准 + 单实例 + 成人主导 + 儿童约束 + 尺寸锚点 + 产品不变量 + 人物身份证 + 运镜方案
3. **可直接复制的提示词正文**（代码块；美区必须含头部 Compliance Lock 与尾部三段声明；全部必须含重力四锁）
4. **风险与合规提示**：AIGC 标签 / 参考图裁剪 / 锁脸边界 / 挂车单一性核对

---

## 五步工作流

1. **看图识品**：提取产品 3D 几何、装配密度、支撑方式、T1–T5 档位，判定最易误判的通用先验。
2. **平台路由**：美区套用 2026-12 合规架构；抖音套用新广告法规则。
3. **装配 5L 模板**：帧基 + 主体锁（产品不变量 + 重力四锁 + 成人主导）+ 场域 + 演进（运镜与剧情）+ 闸门（三段合规声明）。
4. **过 37 项交付闸门 + 运行脚本**：`bin/validate_ecommerce_prompt.py --market us`（含量化重力与合规扫描，任一硬错误禁止交付）。
5. **交付前五问自检**：
   - 它被什么托住？接触处在哪？和人物谁在前？它多大？全片只有它一个吗？
   - 五问任一答不出，立即重写。

---

## 文件地图

| 需要什么 | 读哪个 |
|---|---|
| ★ **美区 2026-12 合规架构（唯一法定基准）** | `references/tiktok-us-compliance-2026-12.md` |
| ★ **重力锚定 + 深度层序 + 支撑白名单（协议 9/10）** | `references/ecommerce-universal-engine.md` |
| ★ 5L 装配结构 + 37 项闸门 + 美区合规模板 | `references/prompt-template.md` |
| ★ 双平台硬隔离矩阵 + 钩子库 + 抖音红线 | `references/douyin-vs-tiktok-rules.md` |
| 我的默认项全表 | `references/personal-defaults.md` |
| 四档对白写法 | `references/dialogue.md` |
| 人物一致性写法 | `references/consistency.md` |
| 能力边界 → 写法要求 | `references/model-notes.md` |
| 实测案例库（含悬空复盘） | `references/cases/INDEX.md` |
| 确定性校验脚本（重力 + 美区合规扫描） | `bin/validate_ecommerce_prompt.py` |

---

## 调用示例

**美区手持类**
```
用 muse-video-prompt-skill 写 TikTok 美区带货提示词
产品：（附图，Image 1 为成品主图）
时长：20 秒（2×10s）
人设：35 岁美国妈妈，客厅
要求：严格走美区 2026-12 合规架构 + 重力锚定，成人主导，产品必须写明支撑方式，零尺寸数字，纯净原片
```

**墙面贴饰类（悬空高危）**
```
用 muse-video-prompt-skill 写美区墙贴带货提示词
产品：（附图，墙贴成品图）
要求：必须写 Wall-Flush Lock 紧贴墙面、四周墙面连续、边缘接触阴影、人物站在树前方、全片仅一件不得复制
```

脚本自动执行重力四锁检查、成人主导锁、尺寸锚点、Clean Footage、解剖学约束与 12 项 Pre-Flight 自检。
