# 5L 提示词装配结构 · 交付闸门（v14.0 · 美区 2026-12 合规架构内置）

> 本文件是提示词装配车间。所有电商视频提示词按 **L1→L5 五层** 自上而下装配，每层只解决一类问题，层与层之间不重叠。
> 正向段只写「会发生什么」，禁止项全部集中在 L5，避免语义打架。
>
> **美区（TikTok Shop US）额外强制**：头部必须带 `[TikTok Shop US Compliance Lock — December 2026]` 三行锁，尾部必须带 Listing + Clean Footage + Anatomical Integrity 三段声明。
> 完整合规细则见 `references/tiktok-us-compliance-2026-12.md`。

---

## 一、5L 五层结构总览（v14.0）

| 层 | 名称 | 解决什么 | 缺了会怎样（真实翻车现象） |
|---|---|---|---|
| **L1** | 帧基 Frame Base | 画幅、时长、iPhone 原生色彩基底 | 画幅错、色调假、时长被压缩、AI 过度锐化 |
| **L2** | 主体锁 Subject Lock | **产品 5 大物理不变量 + 3D 装配密度 + 反通用先验 + 跨切镜守恒 + 人物绝对身份证 + 成人主导锁（美区）** | 换品类立刻变异（条灯变吊灯、气球树变游泳圈）、切镜头变型号、儿童独角戏被 -30 分 |
| **L3** | 场域 Set Field | 目标市场真实环境、冷暖光源、4–6 件静止杂物 | 背景被 AI 清空、光位虚假悬浮、像空旷影棚 |
| **L4** | 演进 Beat Flow | 0–3 秒黄金钩子 + 3–7 秒单一实证 + 7–10 秒生活化收束 + 成人音色口播 | 动作僵硬穿模、第三只手、口播对不上、儿童配音违规 |
| **L5** | 闸门 Gate | 限制清单 + 负向先验封杀 + **美区三段合规声明（Listing / Clean Footage / Anatomical）** | 平台 Mismatch 扣 8 分、夸大尺寸词扣 8 分、遮挡小黄车限流、广告法极限词封号 |

---

## 二、中文装配模板（抖音电商 / 中文提示词直用）

```text
【L1 帧基】9:16 竖屏，约 10 秒。Apple iPhone 17 Pro Max 主摄原生直出，bt709 手机色彩，深景深全画面清晰，保留自然自动曝光：窗外日光轻微过曝、室内暗部带细微传感器颗粒，单手举机有轻微呼吸晃动与手腕移动时的动态微糊。

【L2 主体锁 · 产品】全片全程仅此一件物理实体。
物理不变量：{材质与表面透光性}、{3D本体几何形状与轮廓}、{颜色分区与边界}、{附属部件白名单}、{相对人体或家居参照占比，严禁尺寸数字}。
3D 装配与几何锁：{若为组装/多层产品：层叠紧密咬合零垂直缝隙，完全包裹隐藏内部支撑，保持实心饱满轮廓}。
反通用先验定义：它是一件 {具体形态定义}，绝非 {该品类最容易误判的通用替代形态}。
跨切镜单实例守恒：全片所有镜头与角度推拉中，始终为同一台物理实体，绝不更换型号、绝不改变安装形态。{产品自带标签/标识} 全程正面朝向镜头、正立静止可读。

【重力锚定与接触锁】支撑方式：产品 {平稳放在实木台面上 / 紧贴墙面 / 稳握在右手 / 挂在可见金属钩上 / 吸附在裸露钢板 / 直立在客厅地毯上}，每一帧都能看见明确的物理接触。
接触证据：产品与{墙面/台面/手掌}接触处有一圈柔和接触阴影，接触面四周的环境保持连续不断，贴合边缘有一条细微的遮挡交界。产品绝不被画成半透明叠加图层。
深度层序：人物明确站在产品前方，产品平面绝不切过人物身体、手臂或手掌，绝无半透明重叠。
尺度恒定：产品相对人物的视觉高度保持固定——{树顶星齐肩 / 底座到膝盖}，全片不缩放、不突变。

【L2 主体锁 · 人物】{25–45 岁中国本土成年人}、{发型 + 固定发饰}、{固定耳饰}、{上衣与裤装材质颜色}、{穿戴配饰}，以上跨场景全程保持原位。神态只做自然松弛的日常微表情（自然眨眼与说话微动作，严禁夸张大笑或瞪眼），保留真实毛孔与零碎细发。全程由成年人主导讲解与操作，儿童如有出现仅作生活场景自然背景。

【L3 场域】{真实中国家庭/私家车场景}，{主光源 + 辅光源及其冷暖关系}，周围有 {4–6 件静止日常杂物}，全程不动。

【L4 演进】
  0–3 秒（黄金钩子）：动作已在进行中——{具体的持握、操作或困境反差动作}。从 0.0 秒起有真实环境底噪，人物自然开口说第一句大白话（≤10 字）："{开场白}"
  3–7 秒（单一实证）：只做一个克制的受控验证动作（Tier 2 动作）——{单一物理动作}。自然接下一句："{大白话卖点感受}"
  7–10 秒（生活化收束）：{顺手放下或自然收尾动作}，在动作中间自然结束，不做摆拍或推销手势。

【L5 闸门】
一致性声明：产品比例、颜色、结构、材质严格对应后台商品详情页。
限制清单：不要第三只手、不要多余手指、不要手指遮挡或穿过产品、不要改变产品颜色或结构、不要产品文字乱码、不要夸张表情或磨皮脸、不要单反虚化、不要自动生成字幕或价签、不要出现任何数字尺寸或价格，【针对该品类的通用反向封杀词】。
```

---

## 三、英文装配模板（TikTok Shop 美区直用 · 2026-12 合规版）

> **这份模板已内置五大防火墙，可直接套用。**
> 三处不可删：头部 Compliance Lock、L2 的 Adult Presenter Lock、尾部三段声明。

```text
[TikTok Shop US Compliance Lock — December 2026]
Adult presenter only: a 25-42 year old American creator leads every demonstration and delivers all spoken dialogue in a warm natural American adult voice. If a child appears at all, the child stays in the soft-focus background, never addressing the lens, never speaking, occupying well under twenty percent of frame time.
Single-product fidelity: only the one linked listing product appears in frame. This product's proportions, colors, closures and materials strictly reflect the linked TikTok Shop listing.
Objective sizing only: describe scale through human or household anchors, never through numeric units or subjective size adjectives.

[L1 Frame Base] Vertical 9:16, ~10s. Shot handheld on an Apple iPhone 17 Pro Max main wide camera, native bt709 color profile, deep focus with natural phone auto-exposure (bright window light clips slightly, indoor shadows carry faint sensor grain), subtle single-arm drift and slight motion softness on wrist movement. Realistic skin pores with faint natural forehead sheen from body heat, real sheen-free matte texture.

[L2 Subject Lock · Product & View Lock] Exactly one physical unit throughout all cuts.
View Lock (V-Hero 45-Degree Master Angle): the camera holds an eye-level 45-degree three-quarter angle, showing the full 3D volume from base to top with no axial distortion.
Physical invariants: {material & surface finish}, {3D geometry & silhouette}, {color zoning & boundaries}, {component whitelist}, {scale expressed as comfortable lap scale / forearm length / standard tabletop footprint, ZERO numbers}.
3D Assembly & Silhouette Lock: {for multi-part/tiered items: cascading shingles tightly overlap with ZERO vertical gaps, completely concealing any inner frame, forming a solid dense volume}.
Anti-Category-Prior Definition: It is a {specific physical definition}, definitely not a {common generic category look-alike}.
Cross-Cut Permanence: Across all cuts, pans and angle shifts it remains the exact same physical unit, never substituted. {Product label} faces the lens upright and legible.

[L2 Subject Lock · Gravity & Contact] Support Lock: the product rests {flush against the painted wall | on the solid tabletop | firmly in the right hand | hung from a visible brass hook | magnetically clamped to the bare steel frame | standing upright on the carpet}, with unmistakable physical contact at every frame.
Contact Evidence: a soft contact shadow pools exactly where the product meets the surface, the surrounding surface stays continuous behind and beside it, and a faint occlusion seam runs along the touching edge. The product is never drawn as a floating overlay.
Depth Order Lock: the presenter stands clearly in front of the product, and the product plane never intersects or slices through her body, arms or hands. Zero translucent overlap, zero ghosted layers.
Scale Constancy: the product's apparent height stays fixed relative to the presenter — {its top edge sits at her shoulder line} across the entire clip, with zero zoom drift and zero size jump between cuts.

[L2 Subject Lock · Person & Adult Presenter Lock] A 25-42 year old American creator: {hair with fixed clip/band}, {fixed earrings}, {top and bottom with fabric texture}, {worn accessories}, all holding position across all scenes. Calm conversational micro-expressions only, natural blinking, real pores and fine flyaway hair. This adult leads every demonstration and speaks all lines aloud.

[L3 Set Field] {Authentic US home / car / patio / garage setting}, {key light plus fill light and their color temperature relationship}, plus {4–6 static everyday props} that stay still the whole clip.

[L4 Beat Flow · Adult Spoken Delivery]
  0–3s (0.0s Audio-Onset Hook): Action already underway — {specific hold or interaction}. Continuous low room tone from 0.0s. [Voiceover]: warm natural American adult female voice, conversational, no salesy shouting. "Numeric-free hook line, max 12 words."
  3–7s (Single Controlled Proof): One restrained verification action only — {single action}. Continues smoothly with a first-person sensory claim: "{personal experience line, max 14 words}"
  7–10s (Slice-of-Life Landing): {casual put-down gesture} and the clip ends mid-gesture, with no posed smile and no call to action.

[L5 Gate]
Listing Compliance Note: Proportions, colors, closures, components and materials strictly reflect the linked TikTok Shop listing.
Clean Footage: entirely free of on-screen text, subtitles, discount stickers, floating price badges and watermarks. The lower-right corner is kept completely clear and unobstructed for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands, one left and one right, five fingers each, zero extra limbs, zero anatomical distortion.
Restrictions: solo minor presenting, child voiceover, child endorsing the product, oversized, extra-large, giant, huge, massive, jumbo, 100%, unbreakable, indestructible, cures, guaranteed, forever, cheapest, factory bankrupt, on-screen text, subtitles, price stickers, countdown bubbles, lower-right corner obstruction, Tesla, Ford, Toyota, BMW, Mercedes, Apple logo, Samsung logo, glossy plastic skin, waxy forehead sheen, third hand, extra fingers, product morphing, different product category, numeric size labels, specific prices, {specific generic category exclusions}.
```

---

## 四、美区母婴 / 玩具 / 童装专用模板（白名单合规模板）

> 品类为 **Baby Products / Toys & Hobbies / Kids' Fashion** 时专用。这是唯一被官方认可的「儿童可出现在画面」结构。

```text
[TikTok Shop US Compliance Lock — December 2026 · Kids Category Whitelist Structure]
Adult-led only: the parent-presenter runs the whole video. The child is a passive background presence, never the presenter.

[L1 Frame Base] Vertical 9:16, ~10s. iPhone 17 Pro Max native bt709, deep focus, natural indoor daylight, faint sensor grain, subtle handheld drift.

[L2 Subject Lock · Product] Exactly one physical unit: {product invariants}, {scale as comfortable child-lap size / standard shelf height, ZERO numbers}.

[L2 Subject Lock · Adult Presenter] A 28-38 year old American mother, {hair}, {top with fabric texture}, standing in the foreground holding the product, speaking directly to camera in a warm natural American adult voice. All narration, voiceover and on-camera explanation is performed by this adult.

[L2 Subject Lock · Child Background Constraint] A young child plays quietly in the soft-focus background: never looking at the lens, never speaking, never holding the product up for camera, never presented as endorsing anything, occupying well under twenty percent of frame time.

[L3 Set Field] {US living room with rug and window light}, four to six static household props.

[L4 Beat Flow]
  0–3s: The mother is already holding the product up at chest height, speaking: "I finally found one that survives a real toddler afternoon."
  3–7s: She turns the product slowly to show the seam and texture while the child plays blurred behind her.
  7–10s: She sets it down on the rug and the clip ends mid-motion.

[L5 Gate]
Listing Compliance Note: Proportions, colors, closures, components and materials strictly reflect the linked TikTok Shop listing.
Clean Footage: no on-screen text, no subtitles, no price stickers. Lower-right corner kept completely clear for the TikTok Shop orange basket.
Anatomical Integrity: exactly two natural human hands on the adult, one left and one right.
Child Safety Clause: the child never endorses, never demonstrates, never speaks, and never occupies the frame alone.
Restrictions: solo minor, child voiceover, child presenting the product, child as primary subject, oversized, extra-large, giant, huge, massive, 100%, unbreakable, guaranteed, on-screen text, price stickers, third hand, brand logos.
```

---

## 五、交付闸门总表

### A 组 · 帧基（L1）
1. 首行有画幅（9:16）+ 时长（~10s）
2. 写明 iPhone 17 Pro Max（或 16 Pro）原生直出与 bt709
3. 写明深景深与自然自动曝光特征
4. 写明手持轻微晃动与动态微糊
5. 零出现 cinematic / bokeh / 8k / 电影感

### B 组 · 产品锁（L2）
6. 五项物理不变量全部写全（材质/几何/颜色/白名单/相对占比）
7. 反通用先验排除锁：显式排除该品类最容易误判的 2–3 种通用形态
8. 3D 装配与密集度锁：组装/多层产品锁死层叠无缝隙与实心饱满轮廓
9. 跨切镜单实例守恒锁：切镜头时写死为同一台物理实体
10. 产品自带标识写清朝向，或明确排除主图促销大字
11. 产品大小用人体或家居比例参照，无任何数字尺寸

### C 组 · 人物锁（L2）
12. 发饰、耳饰、衣着、穿戴物逐项点名并声明不动
13. 跨场景剧情中人物衣着材质颜色保持一致
14. 神态限定为自然微表情，禁夸张表情
15. 保留真实毛孔与零碎细发
16. **（美区）成人主导者声明：25–42 岁成年人主导全部演示与台词**

### D 组 · 场域（L3）
17. 场景对应目标市场（美区美式 / 抖音中式）
18. 写明主辅光源与冷暖关系
19. 列出 4–6 件静止杂物并声明全程不动

### E 组 · 演进（L4）
20. 0–3 秒动作已在进行中（H1–H5 钩子）
21. 每段最多一个主要动作（Tier 2 动作）
22. 手部接触点 ≤2，单手操作小件
23. 台词词数合规（英文 ≤25 词 / 中文 ≤35 字），单句短促
24. 结尾在动作中间自然结束
25. **（美区）台词标注 [Voiceover] 成人自然音色**

### F 组 · 重力锚定（L2 重力块，全类目必过）
G1. 有 `Support Lock:` 明确写出 6 种支撑方式之一
G2. 有 `Contact Evidence:` 接触阴影与连续表面声明
G3. 有 `Depth Order Lock:` 人物在前、产品不切过身体
G4. 有 `Scale Constancy:` 相对人物固定高度、不缩放
G5. 有单实例排他：全片仅一件、无第二份
G6. 正向段无 floating / hovering / mid-air / translucent overlay 等悬空表述

### G 组 · 闸门（L5）
26. 价格、尺寸数字、夸大词、医疗功效词全部为零
27. 限制清单包含针对该品类的通用反向封杀词
28. **（美区）Listing 一致性声明已写入**
29. **（美区）Clean Footage 声明含右下角小黄车留白**
30. **（美区）Anatomical Integrity 声明左右各一只手**
31. **（美区）限制清单含 oversized / extra-large / 品牌商标 / 假价签**

> 机械项交 `bin/validate_ecommerce_prompt.py --market us` 跑一遍，零错误再交付。

---

## 六、现象 → 改法速查表

| 你看到的翻车现象 | 改哪一层 | 具体改法 |
|---|---|---|
| **换品类产品被掉包成常见款** | L2 + L5 | 加反通用先验排除锁，L5 点名封杀通用替代品 |
| **组装件层间露空隙/露柱子** | L2 | 加 3D 装配密度锁，声明层叠零缝隙、包裹隐藏立柱 |
| **切镜头后产品换型号** | L2 | 加跨切镜单实例守恒锁 |
| **换场景后人物变脸/换衣服** | L2 | 加跨场景人物绝对身份证 |
| **产品形状花纹变形变扁** | L2 | 物理不变量补到几何外轮廓粒度 |
| **产品标签乱码或被转走** | L2 | 写死正面标签朝向镜头且正立静止可读 |
| **配饰中途消失** | L2 | 逐项点名并声明全程保持原位 |
| **表情夸张、脸发胖、塑料牙** | L2 | 限定自然微表情，夸张表情写进 L5 |
| **第三只手 / 手指粘连** | L4 + L5 | 接触点 ≤2 + Anatomical Integrity 声明 |
| **产品部件丢失** | L4 | 封杀 Tier 3 高危连续拆装 |
| **背景被清空** | L3 | 补 4–6 件静止杂物 |
| **色彩发灰发假** | L1 | 补 bt709 与自然过曝描述 |
| **过度锐利像渲染** | L1 | 补手持晃动与快门微糊 |
| **AI 自造字幕或价签** | L5 | Clean Footage 声明点名禁止 |
| **🆕 儿童独角戏被扣 30 分** | L2 + L5 | 改成人主导结构，儿童退软焦背景，配音换成人 |
| **🆕 用了 oversized 被扣 8 分** | L2 | 换成 comfortable lap scale / standard tabletop footprint |
| **🆕 右下角压字幕被限流** | L5 | 补下角小黄车留白声明 |
| **🆕 特写车标被扣 8 分** | L2 | 改 an American pickup truck / a compact modern SUV |
| **🆕 推 A 挂 B 被判跨类目** | 交付前 | 核对画面只出现挂车那一件商品 |
| **🆕 产品灵异悬空 / 飘在半空** | L2 重力块 | 补 `Support Lock` + `Contact Evidence`，指明 6 种支撑之一 |
| **🆕 产品复制出两三份** | L2 + L5 | 补单实例排他，L5 封杀 second unit / repeated wall pattern |
| **🆕 产品半透明切过人体** | L2 重力块 | 补 `Depth Order Lock`，声明人物在前、产品不切过身体 |
| **🆕 产品忽大忽小** | L2 重力块 | 补 `Scale Constancy`，锚定齐肩或齐膝固定基准 |
| **🆕 墙贴飘在墙面前方** | L2 重力块 | 补 `Wall-Flush Lock`，四周墙面连续 + 边缘接触阴影 |
