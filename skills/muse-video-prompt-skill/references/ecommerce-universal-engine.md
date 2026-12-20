# 全类目电商一致性与实拍质感写死协议（v14.0 美区合规内置版）

> 本协议基于海量真实电商带货视频、汽车工具灯（点亮外壳吞噬/机械变形）、充气气球圣诞树（零件拆解图导致游泳圈变异）、毛毡圣诞树（100%成功标杆）等多轮实测逐帧复盘，并内置 TikTok Shop 美区 2026-12 官方合规架构。
> 解决的核心痛点：**多图输入零件特征平均化、未装配图导致变异、视角漂移致透视畸变、缺少剧情与运镜感、20s/30s跨段二次三次突变、美区四条一票否决红线扣分。**
>
> ⚠️ **美区合规细则以 `references/tiktok-us-compliance-2026-12.md` 为唯一法定基准。**

---

## 一、全类目通用写死底层协议（任何品类 100% 强制执行）

### 协议 0：多图（2–4张）主从消歧与防缝合规则（2–4 Multi-Image Disambiguation Protocol）★★★ 终结变异核心
- **病理**：
  当用户上传 2–4 张图片（如 Image 1 为成品全景，Image 2 为散装零件图，Image 3 为说明书充气嘴），多模态模型的 Vision-Encoder 会将所有图片的特征平均混合。模型不知道“哪张是最终形态”，会误把散装零件（如未组装的中空圆环气球、拆散的螺丝卡扣）直接当成主体，画成叠放的游泳圈或畸形怪胎！
- **写死规则**：
  1. **主从绝对法定层级**：提示词首行必须硬性声明：
     `[Multi-Image Hierarchy Lock (2-4 Images): @Image1 defines 100% of the overall assembled 3D geometry, external volume, and canonical silhouette. @Image2-@Image4 provide secondary surface print, color sheen, and accessory details only. The model must STRICTLY IGNORE any disassembled components, hollow rings, loose tubes, or tool close-ups present in @Image2-@Image4, and NEVER render individual unassembled parts or donut rings. The product is rendered SOLELY as the fully assembled, fully inflated, complete finished product matching @Image1.]`
  2. **终态容积连续性（Solid Finished Volume）**：组装件或充气件必须统一定义为实心连贯整体，绝不出现任何散装零件特征。

---

### 协议 1：视图锁定与影视级动态运镜体系（View Lock & Dynamic Cinematic Grammar）★★★ 运镜与透视核心
- **病理**：
  模型随意生成的“端头对穿垂直视角”或“无规则悬浮镜头”，会导致细长产品在 2D 投影中缩成一点（如细长工作灯缩成大圆饼哑铃），或者让立体树身失去透视层次。
- **写死规则**：
  1. **严禁极端畸变视角**：禁止正上方垂直俯拍、端头轴向透视；
  2. **锁定三大黄金展示视点（View Lock）**：
     - **V-Hero（45° 主视侧景）**：机位位于产品 45° 侧前上方，高度与人眼或手持齐平，完整展现产品的正面发光面/标签面与立体厚度；
     - **V-Orbit（低仰慢摇弧形运镜）**：从齐胸/齐腰低仰角（Low Angle 15°）缓缓向上平移，展现产品挺拔丰满轮廓；
     - **V-Push（定向平滑推轨）**：镜头沿直线缓缓推进 15–20cm，聚焦手部与产品材质的物理交互，背景产生真实自然的纵深位移。
  3. **单镜头单向平滑移动（Single Smooth Vector）**：10 秒单段内只允许一个方向的平滑运镜（推进、侧移或弧形轻摇），严禁 3 秒内来回晃动或突然切镜。

---

### 协议 2：剧情节奏与张力架构（Narrative Pacing & Tension Flow）★★★ 告别干瘪摆拍
为了让电商带货视频兼具爆款吸引力与高级质感，每一段 10 秒必须具备明确的剧情动作流：
- **0–3s 黄金钩子（Hook Beat）**：
  - 拒绝空镜头！0.0s 开场人物已经在特定场景中执行核心动作（手持产品展示、小孩兴奋跑向圣诞树、汽修工弯腰检修）；
  - 0.0s 真实环境底噪即刻同步，第一秒开口说大白话痛点（“还在为挑礼物发愁？” / “今年不买掉叶子的真树”）。
- **3–7s 沉浸实证与物理反馈（Tactile Proof）**：
  - 人物执行 1 个克制的物理交互动作：用手指轻弹金属铝箔叶片产生清脆反光微动、用手轻按发热管、或微倾瓶身让日光掠过；
  - 镜头配合做平滑微推（Push-In），展现材质真实纹理与光影。
- **7–10s 情绪定格与生活化收束（Slice-of-Life Landing）**：
  - 人物自然收回手，后退半步或向镜头露出满意的日常微笑，镜头自然停留在产品与人物同框的温馨/专业全景，在动作中间自然切断。

---

### 协议 3：多段拼接（20s/30s）全状态遗传与对剪流（Chaining & Match Cut Continuity）
- **镜头对剪逻辑（Match Cut）**：
  - Part 1 结尾如果是人物侧面中景，Part 2 开头必须顺滑接续为同一人物的 45° 主动视角或特写推进，保持运动轴线连贯；
- **全状态继承语句（Part 2 / Part 3 必填）**：
  `[Segment Continuity: This is Part 2 continuing directly from Part 1. The product, character, wardrobe, and scene remain 100% physically identical to Part 1, strictly inheriting the exact same physical unit of @Image1. ZERO re-sampling, ZERO model changes across cuts.]`
- **L2 主体锁整段逐字原样复用**，确保拼接点前后产品与人物 100% 同一人、同一物。

---

### 协议 4：双锁一致性契约（Character & Product Contract）

#### 4.1 产品物理不变量（Product Invariants）：
必须从主参考图 `@Image1` 提取 5 项写死：
1. `材质与高光透光`：如金属光泽祖母绿铝箔（glossy metallic emerald-green foil）/ 磨砂工程塑料 / 琥珀色厚玻璃。
2. `3D 宏观几何外廓`：实心饱满圆锥体 / 10:1 纤细笔直长杆 / 刚性瓶身。
3. `色彩分区与连续性`：主色与辅色边界清晰，主功能面（如黄色发光条/绿色叶片）连续不被截断。
4. `组件白名单（Whitelist）`：点名顶饰金星、挂饰，严禁脑补白名单外物品。
5. `人体/家居相对比例（绝对零尺寸数字）`：高到站立幼儿胸前 / 占后备箱一半，严禁写 cm/inch 等数字。

#### 4.2 人物身份不变量（Immutable Persona Passport）：
- 跨场景全片冻结人物特征：发型发饰、固定耳饰、服装材质与颜色（如纯棉海军蓝长袖卫衣 + 浅灰色束口长裤）、自然微表情，全片绝对不换衣服、不换发型。

---

### 协议 5：三层动作安全分级（Zero Mutation & Third-Hand）
- **Tier 1（默认微动）**：呼吸起伏、发丝微动、自拍轻微呼吸感手持晃动。
- **Tier 2（唯一受控主动作）**：单手轻按产品表面、单指轻抚叶片、微倾产品展示反光。
- **Tier 3（高危禁止）**：严禁 10 秒内连续拆装、拔盖、双手交叠抓捏同一处、空中组装充气。

---

### 协议 6：iPhone 17 Pro Max 实拍蒸馏光学（固定注入）
- `Apple iPhone 17 Pro Max 24mm main wide camera, 9:16 vertical, bt709 native color profile, deep focus with natural phone auto-exposure (warm indoor fireplace shadows carrying faint sensor grain, natural window highlight clipping), subtle handheld drift and slight shutter softness on wrist movement. Zero beauty filter, zero studio bokeh, zero cinematic grading.`

---

### 协议 7：美区 2026-12 合规架构内置（TikTok Shop US Compliance Engine）★★★

> **美区全部合规细则以 `references/tiktok-us-compliance-2026-12.md` 为唯一法定基准。本节只列注入位置。**

美区提示词必须按顺序注入以下五道防火墙，缺一条即视为不合规：

#### 7.1 成人主导硬锁（Adult Presenter Hard-Lock）→ 注入 L2 人物层
```text
A 25-42 year old American adult creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice.
```
如涉及母婴/玩具/童装，追加被动约束：
```text
A young child plays quietly in the soft-focus background, never looking at the lens, never speaking, never presenting the product, occupying well under twenty percent of frame time.
```

#### 7.2 客观度量清洗（Size & Claim Purge）→ 注入 L2 产品层
禁用词库：`oversized / extra-large / giant / huge / massive / jumbo / enormous / gigantic`
替换方案：`comfortable lap scale / standard tabletop footprint / forearm length / one-hand hold / standard shelf height`

#### 7.3 纯净原片与小黄车安全区（Clean Footage）→ 注入 L5 闸门
```text
Clean raw camera footage, entirely free of on-screen text, no titles, no subtitles, no discount stickers, no floating price badges, no watermarks. The lower-right corner is kept completely clear and unobstructed for the TikTok Shop orange basket UI.
```

#### 7.4 解剖学完整性（Anatomical Integrity）→ 注入 L5 闸门
```text
Exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
```

#### 7.5 品牌商标中性化（Brand Neutralization）→ 注入 L3 场域层
车厂/数码/潮牌一律替换：
`an American pickup truck` / `a compact modern SUV` / `a standard smartphone` / `a common household laptop`
严禁出现 Tesla / Ford / Toyota / BMW / Mercedes / Audi / Honda / Nissan / Jeep / Apple logo / Samsung / Nike / Adidas / Gucci / Disney 等字样。

---

### 协议 8：中国抖音电商零违规防火墙
- 纯中文提示词 + 接地气普通话/方言口播 + 新广告法极限词过滤 + 零价格 + 零虚假优惠 + 画面纯净无假字幕价签。
- 优先成人主导，儿童仅作生活场景自然出现。

---

### 协议 9：重力锚定与深度层序锁（Gravity Anchor & Depth Order Lock）★★★ 全类目通用，根治灵异悬空

> **本协议适用于全部品类，优先级与美区合规并列。**
> 任何一帧画面里，产品都必须能被观众一眼看出「被什么托住」。看不出来 = 悬空 = 假片。

#### 9A. 重力支撑声明（Gravity Support Declaration）
每一段提示词必须在 L2 主体锁中明确写出产品的支撑方式，只能从下列 6 种中选一种（不允许模糊表述）：

```text
Support Lock: the product rests {on the solid oak tabletop | flush against the painted wall | firmly in the right hand | hung from a visible brass ceiling hook | magnetically clamped to the bare steel frame | standing upright on the carpet floor} with unmistakable physical contact at every frame.
```

#### 9B. 接触面证据锁（Contact Evidence Lock）
光写「放在桌上」不够，必须写出**可观察的接触证据**，否则模型会画成悬浮贴纸：

```text
Contact Evidence: a soft contact shadow pools exactly where the product meets {the wall / the table / the palm}, the surrounding surface stays continuous behind and beside it, and a faint occlusion seam runs along the touching edge. The product is never drawn as a translucent overlay.
```

#### 9C. 深度层序锁（Depth Layer Order Lock）
必须显式声明产品与人物、场景的前后关系，禁止产品切穿人体：

```text
Depth Order Lock: {the presenter stands clearly in front of the wall-mounted product, her body fully occluding the wall behind her} — the product plane never intersects or slices through the presenter's body, arms or hands. Zero translucent overlap, zero ghosted layers.
```

可选写法（按场景替换）：
- 墙贴类：`the presenter stands in front of the flat wall product, the wall stays physically behind her`
- 桌面类：`the product sits on the table between the presenter and the lens`
- 手持类：`the product is in the presenter's hand, the hand occludes the product edge correctly`

#### 9D. 尺度守恒锁（Scale Constancy Lock）
产品相对人物必须有固定基准，全片不得缩放：

```text
Scale Constancy: the product's apparent height stays fixed relative to the presenter — {its top edge sits at her shoulder line / its base reaches her knee / it spans from her waist to her chin} across the entire clip, with zero zoom drift and zero size jump between cuts.
```

#### 9E. 支撑方式白名单（Support Whitelist）
仅允许以下 6 种支撑，其余一律视为悬空：

| 支撑方式 | 适用品类 | 必须写出的证据 |
|---|---|---|
| 五指稳握 | 手持类（香水 / 工具 / 瓶罐 / 数码小件） | 手指接触压痕、指甲与产品分界、投影落在手背 |
| 台面静置 | 桌面类（家电 / 摆件 / 收纳） | 底部接触阴影、底部反光、周围台面连续 |
| 墙面平贴 | 墙贴类（毛毡树 / 墙贴 / 挂画 / 装饰片） | 四周墙面连续、边缘接触阴影、墙面纹理微透出、人物在树前方 |
| 钩钉悬挂 | 悬挂类（灯串 / 挂饰 / 晾衣架 / 吊饰） | 挂钩与基面连接可见、垂坠张力、轻微摆动而非平移漂移 |
| 金属磁吸 | 磁吸类（车载支架 / 检修灯 / 磁吸配件） | 磁铁与钢板贴合边缘、吸附处高光被遮挡 |
| 地面直立 | 落地类（气球树 / 落地灯 / 地毯 / 大件家具） | 底部与地面接触、地面接触阴影向外扩散、无悬空缝隙 |

**任何「无支撑物」的构图，包括：**
- 产品飘在墙面之前但没贴住
- 产品与人物身体半透明重叠
- 产品浮在半空、下方无投影
- 同一产品在画面里出现两份以上

→ **全部判为不可交付，必须重写。**

#### 9F. 墙面贴饰专用锁（Wall-Flush Decor Lock）
扁平墙贴类产品（毛毡树、墙贴、挂画、装饰片）最容易悬空，必须额外写死：

```text
Wall-Flush Lock: the flat felt tree is pressed perfectly flush against the painted interior wall, with the wall surface visibly continuous above, below and around every branch tier. A thin contact shadow traces the entire outer silhouette. The tree never floats in front of the wall plane, never appears semi-transparent, and never renders a second copy anywhere in the room. The presenter stands clearly in front of the tree at all times.
```

#### 9G. 单实例排他（Single-Instance Exclusivity）· 墙面装饰场景加强
墙面装饰的模型先验里有「壁纸重复铺满」的倾向，必须额外封杀：

```text
Exactly one single unit of the product exists anywhere in the room. No second tree, no repeated wall pattern, no mirrored copy, no partial duplicate at the frame edge.
```

限制清单同步封杀：`floating product, hovering object, ghosted duplicate, second unit, repeated wall pattern, translucent overlay, product slicing through the body, product behind the presenter while overlapping her, size jump, scale drift, product suspended in mid-air`

---

### 协议 10：交付前五问验收（Five-Question Gravity Check）★★★ 任何类目通用

一条提示词交付前，必须能用提示词内容回答以下五问。任一问答不出，立即重写：

| # | 问题 | 对应协议 | 答不出的后果 |
|---|---|---|---|
| 1 | **它被什么托住？** 支撑物在画面里能看到吗？ | 9A / 9E | 产品灵异悬空 |
| 2 | **接触处在哪？** 有没有阴影或遮挡交界？ | 9B | 悬浮贴纸感 |
| 3 | **它和人物谁在前？** 会不会切过身体？ | 9C | 半透明穿模叠加 |
| 4 | **它多大？** 相对人物有固定基准吗？ | 9D | 产品忽大忽小 |
| 5 | **全片只有它一个吗？** | 9G | 产品自我复制 |

这五问不需要写进提示词正文，但**生成提示词时必须先在心里答一遍，答不出就补写对应段落**。