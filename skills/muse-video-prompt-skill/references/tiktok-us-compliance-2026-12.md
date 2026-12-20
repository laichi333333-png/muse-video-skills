# TikTok Shop 美区带货合规架构 · 2026年12月执行标准

> **本文件是美区提示词的唯一法定合规基准，优先级高于任何历史写法。**
> 每次生成美区（TikTok Shop US）提示词，必须完整通过本文件的负向红线 + 正向白名单 + 12 项交付前自检。
> 数据来源：2026 年 11–12 月真实处罚案例（5 张官方违规截图）与 CHR/PPS 双轨风控规则。

---

## 零、双轨风控机制（为什么必须严格）

| 分值 | 名称 | 区间 | 后果 |
|---|---|---|---|
| **CHR** | 创作者健康评分 | 0–1,000（新号 200 起） | 200+ 健康；151–199 黄灯限挂车；1–150 不健康失大促；0 永久封禁带货 |
| **PPS** | 达人推广分 | 0.0–5.0（每日更新） | 跌破 3.0 强制移出大促、限制挂车 |

- **90 天扣分重置**：单次违规记录 90 天后自动清除；但 90 天内同类违规达 6 次 → 永久封号。
- **答题回血**：收到扣分后完成政策测试全对，可挽回 CHR 10 分（每 30 天限一次）。

**结论：一次 -30 分未成年违规 ≈ 打掉 15 次合规空间的全部余量，必须零容忍。**

---

## 一、四条一票否决红线（提示词绝对不能碰）

### 红线 1 · 未成年人商业行为（扣 30 分 + 封提现 60 天 + 掉小黄车 + 深度限流）
**这是本站最重的罚则。**

禁止清单：
- ❌ 单独未成年人出镜带货（Solo Minor）
- ❌ 儿童声音担任旁白、配音、推销（含 AI 生成的幼童声、正太音、萝莉音）
- ❌ 儿童在镜头前展示使用、介绍功能、说购买导向台词
- ❌ 虚假成人陪同（仅画面边缘伸出一只成人手，不算有效陪同）

官方原话：
> "People under 18 may appear or react briefly in the video, but should not endorse or present the product. Any voiceover, narration, or on-camera presentation must be provided by an adult. These requirements apply to promotional content even when an adult is present on-camera or supervising off-camera."

**推论：即便卖儿童玩具、毛毡树、气球树，只要挂了小黄车，儿童独角戏 = 直接 -30 分。**

### 红线 2 · 商品推广不一致（扣 8 分 + 封提现 60 天）
- ❌ **虚标尺寸**：视频展示大小与 Listing 物理规格不符
- ❌ **展示不存在的 SKU**：视频里有某个颜色/按键/附件，Listing 没这个选项
- ❌ **品类错配**：视频推 A，小黄车挂 B（如推投影灯挂毛毡树）
- ❌ **商品虚化**：产品全程只作模糊背景，没有清晰真实展示

机审原理：AI 多模态会提取字幕、口播台词、画面物体与人体相对比例，自动与 Listing SKU 对账。

### 红线 3 · 欺诈性 AI 合成内容（限流 / 0 播放 / 扣 8 分）
- ❌ AI 渲染乱码英文、无意义拼写、畸变字符
- ❌ AI 生成虚假促销角标（假 `$0.99`、假折扣横幅、假倒计时气泡）
- ❌ **遮挡右下角官方交互区（Orange Basket）**——严禁任何字幕、图标、手势压在右下角

### 红线 4 · 绝对化功效与虚假宣称（扣 8–24 分）
| 类型 | 禁用表达 |
|---|---|
| 绝对安全 | `100% theft-proof`, `impossible to steal`, `guarantees zero break-ins` |
| 绝对材质 | `unbreakable`, `indestructible`, `military-grade armor`, `lasts forever` |
| 极限功效 | `instant cold in 1 second`, `cools 50 degrees instantly` |
| 医疗根治 | `cures pain permanently`, `eliminates inflammation`, `medical-grade therapy` |
| 虚假紧迫 | `Factory bankrupt`, `Selling for $1 today only`, `TikTok pays 95%` |

### 附加红线 · 第三方知识产权（扣 8–16 分）
- ❌ 特写汽车品牌 Logo（Tesla / Ford / BMW / Mercedes / Toyota）
- ❌ 特写数码品牌 Logo（Apple / Samsung）
- ❌ 奢侈品、动漫 IP、潮牌大牌无授权露标

**处理方式：一律中性化描述。**
`an American pickup truck` / `a compact modern SUV` / `a common household laptop` / `a standard smartphone`。

---

## 二、正向白名单（合法且算法加权，不要过度保守）

防违规不能把画面做成死板广告，以下结构是官方认可并推荐的。

### 白名单 1 · 未成年人参与的唯一合规结构

适用品类：母婴用品、儿童玩具、童装童鞋。

**「成人主导 + 儿童被动试用」四要素：**

| 位置 | 内容 |
|---|---|
| 画面前景 | 25–40 岁成年人（宝妈/奶爸）手持商品，面对镜头或第一人称自然解说 |
| 画面背景/中景 | 儿童在旁边自然玩耍、试穿、佩戴，**不直视镜头，不背书不推销** |
| 声音轨道 | **100% 成年人自然嗓音**配音或现场同期声 |
| 出镜比例 | 儿童单独画面 **≤ 全片 20%**，且绝不独立主导 |

标准注入句：
```text
The adult presenter (late twenties to early forties) stands in the foreground holding the product and speaks directly to camera with a warm natural American adult voice. A young child plays quietly in the soft-focus background, never looking at the lens, never speaking, never presenting the product, occupying well under twenty percent of the frame time.
```

### 白名单 2 · 商品展示 1:1 物理真实感
- **真实人体比例**：手持时手指与产品边缘接触自然，比例与实物 1:1，不用广角夸大
- **真实生活切片交互**：
  - 家居类 → 真实沙发、地毯、玄关完成开箱、安装、抚摸材质、折叠收纳
  - 厨房/3C 类 → 真实插电、按键、指示灯微弱亮起、运转微振动
  - 服饰类 → 真实面料褶皱、垂坠感、走动时动态拉伸

### 白名单 3 · 合规口播句式（主观体验替代客观断言）

| ❌ 禁用（客观绝对） | ✅ 推荐（主观真实体验） |
|---|---|
| This blanket is oversized and huge. | This fits across my lap comfortably. |
| 100% leak-proof forever. | Kept everything dry on our two-hour drive. |
| Best quality on the market. | Honestly didn't expect this quality for a daily household item. |
| Cures back pain permanently. | Made my back feel less stiff after a long day of sitting. |

标准句式库（直接可用）：
```text
"In my personal routine, this made packing so much easier."
"The fabric feels noticeably thick and soft to the touch."
"Keeps my backseat organized without taking up extra space."
"Honestly didn't expect this quality for a daily household item."
```

### 白名单 4 · AIGC 披露准则
- 允许使用 AI 生成或实拍增强，但**发布时必须勾选 "AI-generated content" 标签**
- 画面必须追求 100% 真实原生摄影质感：iPhone 原生、自然光、弱噪点、真实皮肤毛孔
- 交付时固定提醒用户勾选标签

---

## 三、隐形限流因素（不扣分但杀流量）

| 现象 | 算法后果 | 提示词防御写法 |
|---|---|---|
| **蜡像假人 / 恐怖谷** | 额头镜面反光、磨皮过度、眼球呆滞不眨眼 → 自动降权 | 写 `matte natural skin texture with visible pores, faint forehead sheen from real body heat, natural blinking` |
| **肢体畸变 / 第三只手** | 三条手臂、悬浮手指、手掌正反错乱 → 入劣质内容池禁投流 | 写 `exactly two natural human hands, one left and one right, five fingers each, no extra limbs` |
| **动态穿模 / 物体融化** | 手指穿透瓶身、管子与地面融合、盒子像橡皮泥变形 | 写接触面分界 + 刚体形态锁 |
| **纯 PPT 幻灯片** | 3 张白底图加动效转场 → 极度降权 | 必须真实动态交互连贯实拍 |

---

## 四、类目特殊准入细则

### 美妆个护（Beauty & Personal Care）
- ❌ 禁："7天祛斑"、"永久除皱"、`100% chemical-free`、`pure natural zero irritation`
- ❌ 禁：滤镜制造夸张前后对比（前调黑后调亮磨皮）
- ✅ 允许：展示乳霜延展性、吸收质感、上妆服帖度、真实肤质变化

### 保健补剂（Health Supplements）
- ❌ 禁：治疗、诊断、预防任何疾病（无 FDA 认证声明）；快速减肥、不运动暴瘦
- ✅ 允许：日常健康习惯配合、口感风味、独立便携包装

### 汽车用品（Auto Accessories）
- ❌ 禁：露出车厂车标；"100%防盗"、"永不损坏"
- ✅ 允许：`an American pickup truck`、`a compact modern SUV`；展示物理防撬阻力、遮阳隔热真实体感

### 节日装饰与玩具（Holiday Decor & Toys）
- ❌ 禁：独留幼儿出镜推广；`Oversized` 等虚标尺寸词
- ✅ 允许：年轻父母人设展示悬挂、点亮、收纳过程，强调家庭温馨

---

## 五、五大代码级防火墙（每条美区提示词强制注入）

### 防火墙 1 · 人设年龄与主导者硬锁（Persona Hard-Lock）
主角必须声明为 `25-42 year old adult creator / mother / father`。

有儿童参与时强制注入：
```text
The adult presenter leads all demonstrations in the foreground. A child appears only in the soft-focus background playing quietly, never looking at the lens, never speaking, never presenting the product.
```

### 防火墙 2 · 客观度量与防夸张词汇清洗（Size & Claim Purge）
正则过滤词库：
```regex
/\b(oversized|extra-large|extra large|giant|huge|massive|jumbo|100%|cure|cures|indestructible|unbreakable|bankrupt|cheapest|best|guaranteed|forever|miracle)\b/gi
```
自动替换为：
`standard size` → `ergonomic tabletop scale` → `solid build` → `practical daily fit` → `comfortable lap scale`

### 防火墙 3 · 纯净原片指令注入（Clean Footage Directive）
每条美区提示词 L5 闸门强制追加：
```text
Clean raw camera footage, entirely free of on-screen text, no titles, no subtitles, no discount stickers, no floating price badges, no watermarks. Keep the lower-right corner completely clear and unobstructed for the TikTok Shop orange basket UI.
```

### 防火墙 4 · 真人实拍光学与解剖学约束（Realism & Hand Conservation）
```text
Shot on an Apple iPhone 17 Pro Max main wide camera, 9:16 vertical, native bt709 color profile, deep focus with natural phone auto-exposure, realistic skin pores and fine flyaway hair, soft natural room lighting. Exactly two natural human hands, one left and one right, five fingers each, zero anatomical distortion, zero extra limbs.
```

### 防火墙 5 · 成人台词与主观体验口播焊死（Adult Spoken Dialogue）
```text
[Voiceover]: Warm natural American adult female voice, conversational, no salesy shouting, sharing an everyday honest reaction. All narration, voiceover and on-camera speech is performed by an adult.
```

---

## 六、12 项交付前自检（任何一项 FAIL 禁止交付）

| # | 检查项 | FAIL 条件 |
|---|---|---|
| 01 | 主角年龄 | 核心演示者不是成年人（儿童独角戏） |
| 02 | 配音属性 | 台词声音不是成年人音色（儿童配音/萝莉音） |
| 03 | 尺寸词汇 | 未排除 Oversized / Extra-large / Giant / Huge / Massive |
| 04 | 挂车单一性 | 展示了非目标商品（卖树却特写投影灯） |
| 05 | 画面纯净度 | 未声明无字幕、无假价格角标、无水印 |
| 06 | 功效宣称 | 出现 100% / 根治 / 永不损坏 / unbreakable |
| 07 | 紧迫感合规 | 出现工厂破产、仅剩3件、Selling for $1 |
| 08 | 解剖学完整 | 未锁死左右两只手，存在多肢风险 |
| 09 | 皮肤光学 | 出现 glossy smooth skin / 蜡像塑料反光 |
| 10 | 品牌商标 | 特写 Tesla / Ford / Apple / Samsung 等 Logo |
| 11 | 小黄车安全 | 未预留右下角安全区 |
| 12 | 生活切片感 | 动作是死板广告摆拍而非自然生活使用 |

---

## 七、美区提示词强制首尾模板

### 头部（放在提示词最前）
```text
[TikTok Shop US Compliance Lock — December 2026]
Adult presenter only: a 25-42 year old American creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice. If a child appears at all, the child stays in the soft-focus background, never addressing the lens, never speaking, occupying well under twenty percent of frame time.
Single-product fidelity: only the one linked listing product appears in frame. This product's proportions, colors, closures and materials strictly reflect the linked TikTok Shop listing.
Objective sizing only: describe scale through human or household anchors, never through numeric units or subjective size adjectives.
```

### 尾部（L5 闸门末尾）
```text
Listing Compliance Note: Proportions, colors, components and materials strictly reflect the linked TikTok Shop listing.
Clean Footage: entirely free of on-screen text, subtitles, discount stickers, floating price badges and watermarks. Lower-right corner kept completely clear for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
Restrictions: solo minor presenting, child voiceover, child endorsing the product, oversized, extra-large, giant, huge, massive, 100%, unbreakable, indestructible, cures, guaranteed, forever, cheapest, factory bankrupt, on-screen text, subtitles, price stickers, countdown bubbles, lower-right corner obstruction, brand logos of Tesla, Ford, Toyota, BMW, Mercedes, Apple, Samsung, glossy plastic skin, waxy forehead sheen, third hand, extra fingers, product morphing, different product category, numeric size labels, specific prices.
```

---

## 八、与旧版美区规则的差异（迁移说明）

| 项目 | 旧版（v13 及以前） | 新版（2026-12 合规架构） |
|---|---|---|
| 未成年人 | 没写，甚至有儿童独角戏案例 | **绝对硬锁**：成人主导，儿童仅软焦背景，成人配音 |
| 夸大词 | 只禁 best/100%/guaranteed | **新增** oversized / extra-large / giant / huge / massive |
| 画面文字 | 禁字幕价签 | **新增** 右下角小黄车安全区硬性留白 |
| 品牌商标 | 没写 | **新增** 车标/数码 Logo 必须中性化 |
| 人设年龄 | 模糊 | **锁定 25–42 岁成年人** |
| 解剖学 | 提第三只手 | **升级为左右各一、五指的确定性约束** |
| 正向白名单 | 无 | **新增** 母婴/节日类合法结构、主观口播句式库 |
| 自检项 | 26 项通用 | **新增 12 项美区专有 Pre-Flight** |
