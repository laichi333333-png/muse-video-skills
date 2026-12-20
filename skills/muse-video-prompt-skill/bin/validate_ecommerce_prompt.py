#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Muse v14 电商提示词硬检脚本（含 TikTok Shop 美区 2026-12 合规架构）

用途：在交付前对提示词文本做确定性扫描。

检查项：
  A. 通用违规（两个市场共用）
     1. 价格与货币符号
     2. 尺寸数字与单位
     3. 夸大/医疗/广告法极限词
     4. 抽象 AI 摄影词
     5. 正向段误用否定词
  B. 美区 TikTok Shop 2026-12 专有（--market us 时生效）
     6. 未成年人主导风险（solo minor / 儿童配音）
     7. 主观夸大尺寸词（oversized / extra-large / giant / huge / massive）
     8. 第三方品牌商标（Tesla / Ford / Apple / Samsung ...）
     9. 小黄车右下角安全区声明缺失
    10. 纯净原片声明缺失（无字幕/无价签）
    11. 解剖学约束缺失（左右各一只手）
    12. 成人主导者声明缺失
  C. 抖音专有（--market cn）
    13. 光学底座缺失
    14. 限制清单缺失

用法:
  python validate_ecommerce_prompt.py --market us --file prompt.txt
  python validate_ecommerce_prompt.py --market cn --text "..."
"""
import argparse
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------------- 通用词库

PRICE_PATTERNS = [
    r"\$\s*\d+",
    r"￥\s*\d+",
    r"\d+\s*元",
    r"\d+(?:\.\d+)?\s*折",
    r"\b(?:cheapest|lowest price|limited time|flash sale|discount price|only \$)\b",
    r"(?:最低价|全网最低|亏本|原价|秒杀价|限时抢购)",
    r"\b\d+\s*%\s*off\b",
]

SIZE_UNIT_PATTERNS = [
    r"\b\d+(?:\.\d+)?\s*(?:inch|inches|in|cm|mm|ft|feet|m|ml|oz|fl\.?\s*oz|pcs|pc|pack|packs|g|kg|lb|lbs)\b",
    r"\b\d+(?:\.\d+)?\"",
    r"\d+(?:\.\d+)?\s*(?:厘米|毫米|英寸|英尺|毫升|克|千克|斤|件套|只装|片装)",
]

BANNED_CLAIMS = [
    r"\b(?:best|top\s*1|#1|number\s*one|perfect|guaranteed|forever|miracle|magic|cures?|prevents|indestructible|unbreakable|100%)\b",
    r"(?:最好|绝对|全网销冠|国家级|顶级|永久|100%|零甲醛|彻底解决|修复细胞|治疗|防脱发|根治)",
    r"(?:第一名|第一品牌|全网第一|销量第一|行业第一|排行第一)",
    # 美区 2026-12 新增绝对化功效
    r"\b(?:theft-proof|impossible to steal|guarantees zero break-ins|military-grade armor|lasts forever|instant cold|eliminates inflammation|medical-grade therapy)\b",
    # 虚假紧迫感
    r"\b(?:factory bankrupt|warehouse bankrupt|selling for \$1|tiktok pays 95%|only \d+ left)\b",
]

ABSTRACT_AI_WORDS = [
    r"\b(?:cinematic|bokeh|rim light|studio lighting|8k|4k ultra|masterpiece|stunning|photorealistic|hyperrealistic|unreal engine)\b",
    r"(?:电影感|大片感|完美无瑕|惊艳|单反虚化|商业棚拍)",
]

POSITIVE_NEGATION_WORDS = [
    r"\b(?:no|not|never|without|avoid)\b",
]

# 允许的相机光学参数（非产品尺寸，不视为违规）
CAMERA_PARAM_WHITELIST = [
    r"\b16\s*mm\b", r"\b24\s*mm\b", r"\b26\s*mm\b", r"\b28\s*mm\b",
    r"\b35\s*mm\b", r"\b50\s*mm\b", r"\bf\s*/\s*1\.\d+\b", r"\b1\.78\b",
    r"\b90-degree\b", r"\b45-degree\b", r"\b30-degree\b", r"\b15-degree\b",
]

# ------------------------------------------------- 美区 2026-12 专有词库

# 主观夸大尺寸词（触发 -8 Mismatch）
US_SIZE_CLAIM_WORDS = [
    r"\boversized\b", r"\bextra[\s-]?large\b", r"\bgiant\b", r"\bhuge\b",
    r"\bmassive\b", r"\bjumbo\b", r"\benormous\b", r"\bgigantic\b",
    r"\bvery big\b", r"\bsuper[\s-]?large\b",
]

# 未成年人主导风险词
MINOR_WORDS = [
    r"\bchild\b", r"\bchildren\b", r"\bkids?\b", r"\btoddler\b", r"\bbaby\b",
    r"\binfant\b", r"\bboy\b", r"\bgirl\b", r"\bminor\b", r"\bteen(?:ager)?\b",
    r"(?:儿童|小孩|孩子|幼儿|宝宝|婴儿|男童|女童|青少年|小朋友)",
]

# 成人主导者合法表述（命中任一即视为已声明成人主导）
ADULT_LEAD_MARKERS = [
    r"\badult\b", r"\bpresents?\b", r"\bpresenter\b", r"\bforeground\b",
    r"\bmother\b", r"\bmom\b", r"\bfather\b", r"\bdad\b", r"\bparent\b",
    r"\b25\s*-\s*4[0-9]\b", r"\btwenties\b", r"\bthirties\b", r"\bforties\b",
    r"\bcreator\b", r"\bvoiceover\b", r"\bwoman\b", r"\bman\b",
]

# 儿童配音风险（儿童 + 声音类词同现）
CHILD_VOICE_WORDS = [
    r"\bchild(?:'s)?\s+voice\b", r"\bkid(?:'s)?\s+voice\b",
    r"\bhigh[\s-]?pitched\s+child\b", r"\blittle\s+girl\s+voice\b",
    r"\blittle\s+boy\s+voice\b", r"\btoddler\s+voice\b",
    r"(?:儿童配音|童声|萝莉音|正太音|小孩声音)",
]

# 第三方品牌商标
BRAND_LOGOS = [
    r"\btesla\b", r"\bford\b", r"\btoyota\b", r"\bbmw\b", r"\bmercedes\b",
    r"\baudi\b", r"\bhonda\b", r"\bchevrolet\b", r"\bnissan\b", r"\bjeep\b",
    r"\bapple\s+logo\b", r"\bsamsung\b", r"\bnike\b", r"\badidas\b",
    r"\bgucci\b", r"\blouis\s+vuitton\b", r"\bchanel\b", r"\brolex\b",
    r"\bdisney\b", r"\bmarvel\b", r"\bpokemon\b",
]

# 品牌中性化白名单（出现这些即视为已脱敏，不判违规）
BRAND_NEUTRAL_MARKERS = [
    r"\bgeneric\b", r"\bunbranded\b", r"\bneutrali[sz]ed\b",
    r"\blogo[\s-]?free\b", r"\bno\s+visible\s+brand\b",
    r"\bamerican\s+pickup\s+truck\b", r"\bcompact\s+modern\s+suv\b",
]

# ------------------------------------------------- 重力锚定（全类目通用）

# 正向段出现这些词 = 产品悬空
FLOATING_WORDS = [
    r"\bfloating\b", r"\bhovering\b", r"\bsuspended\s+in\s+(?:mid[\s-]?air|the\s+air)\b",
    r"\bmid[\s-]?air\b", r"\blevitating\b", r"\bghosted\b", r"\btranslucent\s+overlay\b",
    r"(?:悬空|漂浮|悬浮|飘在|半透明叠加)",
]

# 合法支撑声明标记（命中任一即视为已声明支撑）
SUPPORT_MARKERS = [
    r"\bsupport\s+lock\b",
    r"\brests?\s+(?:on|against)\b",
    r"\bflush\s+against\b", r"\bwall[\s-]?flush\b",
    r"\bmounted\s+(?:on|to|flat)\b",
    r"\bhung\s+from\b", r"\bhung\s+on\b",
    r"\bmagnetically\s+(?:clamped|attached|mounted)\b",
    r"\bstanding\s+upright\s+on\b",
    r"\bheld\s+(?:firmly\s+)?in\s+(?:his|her|the)\b",
    r"\b(?:sits?|rests?)\s+on\s+the\b",
    r"(?:贴在墙上|挂在墙|平贴墙面|稳握|放在台面|立在|吸附在)",
]

# 接触证据标记
CONTACT_EVIDENCE_MARKERS = [
    r"\bcontact\s+shadow\b",
    r"\bcontact\s+evidence\b",
    r"\bocclusion\s+seam\b",
    r"\bsurface\s+(?:stays?\s+)?continuous\b",
    r"\bsurrounding\s+surface\b",
    r"(?:接触阴影|接触面|遮挡交界)",
]

# 深度层序标记
DEPTH_ORDER_MARKERS = [
    r"\bdepth\s+(?:order|layer)\b",
    r"\bstands?\s+(?:clearly\s+)?in\s+front\s+of\b",
    r"\bnever\s+intersect\w*\b",
    r"\bocclud\w+\s+the\s+wall\b",
    r"\bin\s+front\s+of\s+the\b",
    r"(?:站在.{0,6}前方|深度层序|不切过|不穿过身体)",
]

# 尺度守恒标记
SCALE_CONSTANCY_MARKERS = [
    r"\bscale\s+constancy\b",
    r"\bapparent\s+(?:height|size)\s+(?:stays?\s+)?fixed\b",
    r"\brelative\s+to\s+the\s+presenter\b",
    r"\bzero\s+(?:zoom\s+drift|size\s+jump)\b",
    r"(?:尺度守恒|相对人物|不缩放|尺寸不变)",
]

# 单实例排他标记（墙面装饰场景加强）
SINGLE_INSTANCE_MARKERS = [
    r"\bexactly\s+one\s+(?:single\s+)?(?:physical\s+)?unit\b",
    r"\bno\s+second\s+(?:unit|tree|copy)\b",
    r"\bsingle[\s-]?instance\b",
    r"\bnever\s+(?:render|render\s+a\s+second|appear)\s+a\s+second\b",
    r"(?:仅此一件|全片唯一|不得复制)",
]


def split_positive_and_negative(text: str):
    markers = [
        "【L5",
        "[L5",
        "[Restrictions",
        "Restrictions:",
        "限制清单：",
        "限制清单:",
        "[硬性限制清单",
        "硬性限制清单",
        "Negative Lock",
        "[Listing Compliance Note",
        "[Clean Footage",
    ]
    cut = len(text)
    for m in markers:
        idx = text.find(m)
        if idx != -1 and idx < cut:
            cut = idx
    return text[:cut], text[cut:]


def mask_camera(s: str) -> str:
    out = s
    for wp in CAMERA_PARAM_WHITELIST:
        out = re.sub(wp, "<CAM>", out, flags=re.IGNORECASE)
    return out


def any_match(patterns, text: str) -> bool:
    for p in patterns:
        if re.search(p, text, re.IGNORECASE):
            return True
    return False


def scan_us_compliance(text: str, pos_part: str):
    """美区 TikTok Shop 2026-12 专有四层合规检查。"""
    errors = []
    warnings = []
    whole = text

    # ---- 6. 未成年人主导风险
    has_minor = any_match(MINOR_WORDS, whole)
    has_child_voice = any_match(CHILD_VOICE_WORDS, whole)
    has_adult_lead = any_match(ADULT_LEAD_MARKERS, pos_part)

    if has_child_voice:
        errors.append(
            "[未成年配音 -30分风险] 命中儿童配音表述，任何旁白/口播必须由成年人完成"
        )

    if has_minor and not has_adult_lead:
        errors.append(
            "[未成年主导 -30分风险] 出现未成年人且未声明成人主导，"
            "必须写明 25-42 year old adult presenter 主导，儿童仅软焦背景"
        )
    elif has_minor and has_adult_lead:
        # 已声明成人主导，检查是否写明儿童被动约束
        passive_ok = re.search(
            r"(soft[\s-]?focus|background|never\s+looking|never\s+speaking|not\s+(?:addressing|presenting))",
            whole,
            re.IGNORECASE,
        )
        if not passive_ok:
            warnings.append(
                "[未成年被动约束缺失] 已声明成人主导，但建议补写："
                "child stays in soft-focus background, never looking at lens, never speaking"
            )

    # ---- 7. 主观夸大尺寸词
    for p in US_SIZE_CLAIM_WORDS:
        for m in re.finditer(p, mask_camera(pos_part), re.IGNORECASE):
            errors.append(
                f"[夸大尺寸词 -8分风险] 正向段命中 `{m.group(0)}`，"
                f"改用 standard size / comfortable lap scale 等客观表述"
            )

    # ---- 8. 第三方品牌商标
    brand_hit = False
    for p in BRAND_LOGOS:
        for m in re.finditer(p, whole, re.IGNORECASE):
            brand_hit = True
            errors.append(
                f"[品牌商标 -8~16分风险] 命中 `{m.group(0)}`，"
                f"改为中性化描述（an American pickup truck / a standard smartphone）"
            )
            break
    if brand_hit and any_match(BRAND_NEUTRAL_MARKERS, whole):
        warnings.append("[品牌脱敏] 已出现中性化表述，请确认商标字样已完全移除")

    # ---- 9. 小黄车右下角安全区
    if not re.search(
        r"(lower[\s-]?right|bottom[\s-]?right|orange\s+basket|safe\s+area)",
        whole,
        re.IGNORECASE,
    ):
        errors.append(
            "[小黄车安全区缺失] 必须声明右下角留白："
            "keep the lower-right corner completely clear for the TikTok Shop orange basket"
        )

    # ---- 10. 纯净原片声明
    pure_kw = re.search(
        r"(no\s+on[\s-]?screen\s+text"
        r"|free\s+of\s+on[\s-]?screen\s+text"
        r"|no\s+subtitles"
        r"|no\s+discount\s+stickers"
        r"|clean\s+raw\s+camera\s+footage"
        r"|entirely\s+free\s+of)",
        whole,
        re.IGNORECASE,
    )
    if not pure_kw:
        errors.append(
            "[纯净原片缺失] 必须声明：no on-screen text, no subtitles, "
            "no discount stickers, no floating price badges"
        )

    # ---- 11. 解剖学约束
    if not re.search(
        r"(exactly\s+two\s+(?:natural\s+)?human\s+hands|one\s+left\s+(?:hand\s+)?and\s+one\s+right)",
        whole,
        re.IGNORECASE,
    ):
        warnings.append(
            "[解剖学约束缺失] 建议补写：exactly two natural human hands, "
            "one left and one right, zero extra limbs"
        )

    # ---- 12. 成人主导者声明
    if not has_adult_lead:
        errors.append(
            "[成人人设缺失] 必须声明主角为 25-42 year old American adult creator"
        )

    # ---- 光学底座
    if "iPhone 17 Pro Max" not in whole and "iPhone 16 Pro" not in whole:
        warnings.append("[光学底座缺失] 未检测到 iPhone 实拍引擎锚点")

    # ---- Listing 一致性声明
    if not re.search(r"listing", whole, re.IGNORECASE):
        warnings.append("[合规声明缺失] 建议补充 TikTok Shop Listing 一致性声明")

    # ---- 语种隔离
    body_no_bracket = re.sub(r"\[[^\]]+\]", "", whole)
    cn_hits = re.findall(r"[\u4e00-\u9fff]+", body_no_bracket)
    if cn_hits:
        errors.append(
            f"[美区语种隔离违规] 英文提示词正文含中文: {' / '.join(cn_hits[:5])}"
        )

    # ---- 正向段否定词（提醒性质）
    pos_clean = re.sub(
        r"\b(?:zero beauty filter|zero studio rim light|zero artificial sharpening|"
        r"zero color grading|zero exaggerated|zero numeric|zero extra limbs|"
        r"zero anatomical distortion)\b",
        "",
        pos_part,
        flags=re.IGNORECASE,
    )
    for pat in POSITIVE_NEGATION_WORDS:
        hits = [m.group(0) for m in re.finditer(pat, pos_clean, flags=re.IGNORECASE)]
        if hits:
            warnings.append(
                f"[正向段否定词提醒] 正向段出现 `{', '.join(hits[:5])}`，"
                f"建议尽量转入末尾 Restrictions 区"
            )
            break

    return errors, warnings


def scan_gravity_anchor(text: str, pos_part: str):
    """协议 9：重力锚定与深度层序（全类目通用，两个市场都查）。"""
    errors = []
    warnings = []
    whole = text

    # 9A/9E 支撑声明
    if not any_match(SUPPORT_MARKERS, whole):
        errors.append(
            "[重力支撑缺失 / 协议9A] 未声明产品被什么托住，"
            "必须写 Support Lock: rests {on the tabletop|flush against the wall|firmly in the right hand|...}"
        )

    # 9B 接触证据
    if not any_match(CONTACT_EVIDENCE_MARKERS, whole):
        warnings.append(
            "[接触证据缺失 / 协议9B] 建议补写：a soft contact shadow pools where the product "
            "meets the surface, the surrounding surface stays continuous"
        )

    # 9C 深度层序
    if not any_match(DEPTH_ORDER_MARKERS, whole):
        errors.append(
            "[深度层序缺失 / 协议9C] 未声明产品与人物前后关系，"
            "必须写 Depth Order Lock: the presenter stands clearly in front of the product, "
            "the product plane never intersects the presenter's body"
        )

    # 9D 尺度守恒
    if not any_match(SCALE_CONSTANCY_MARKERS, whole):
        warnings.append(
            "[尺度守恒缺失 / 协议9D] 建议补写：the product's apparent height stays fixed "
            "relative to the presenter, zero size jump between cuts"
        )

    # 9G 单实例排他
    if not any_match(SINGLE_INSTANCE_MARKERS, whole):
        warnings.append(
            "[单实例排他缺失 / 协议9G] 建议补写：exactly one single physical unit, "
            "no second unit anywhere in the room"
        )

    # 正向段出现悬空词 = 硬错（但排除 "never drawn as floating" 这类否定式约束）
    neg_prefix = re.compile(
        r"(?:\bnever|\bnot|\bno\b|\bwithout|\bzero|\bavoid|\bnone)\s+"
        r"(?:[\w,'\-\s]{0,45}?)$",
        re.IGNORECASE,
    )
    for p in FLOATING_WORDS:
        for m in re.finditer(p, pos_part, re.IGNORECASE):
            before = pos_part[max(0, m.start() - 60):m.start()]
            if neg_prefix.search(before):
                continue  # 这是禁止性表述，属于合规写法
            errors.append(
                f"[悬空违规 / 协议9] 正向段命中 `{m.group(0)}`，"
                f"产品必须有可见支撑，禁止飘浮/半透明叠加/悬在半空"
            )

    return errors, warnings


def scan(text: str, market: str):
    errors = []
    warnings = []
    pos_part, neg_part = split_positive_and_negative(text)

    masked_pos = mask_camera(pos_part)

    # ---- 通用 4 类（只作用于正向段）
    for label, patterns in [
        ("价格/促销违规", PRICE_PATTERNS),
        ("尺寸/数量数字违规", SIZE_UNIT_PATTERNS),
        ("夸大/医疗/极限词违规", BANNED_CLAIMS),
        ("抽象AI摄影词", ABSTRACT_AI_WORDS),
    ]:
        for pat in patterns:
            for m in re.finditer(pat, masked_pos, flags=re.IGNORECASE):
                errors.append(f"[{label}] 正向段命中 `{m.group(0)}`")

    # ---- 限制清单区只查带真实数字的硬违规
    hard_price = re.compile(r"(?:\$\s*\d|￥\s*\d|\d+\s*元|\d+(?:\.\d+)?\s*折)")
    hard_size = re.compile(
        r"\b\d+(?:\.\d+)?\s*(?:inch|inches|cm|mm|ft|feet|ml|oz|pcs)\b"
        r"|\b\d+(?:\.\d+)?\s*(?:厘米|英寸|毫米|毫升)"
    )
    masked_neg = mask_camera(neg_part)
    for pat, name in [(hard_price, "价格"), (hard_size, "尺寸")]:
        for m in pat.finditer(masked_neg):
            errors.append(f"[{name}硬违规] 限制清单区出现具体数字 `{m.group(0)}`")

    if market == "us":
        e2, w2 = scan_us_compliance(text, pos_part)
        errors.extend(e2)
        warnings.extend(w2)

    elif market == "cn":
        if "iPhone 17 Pro Max" not in text:
            warnings.append("[光学底座缺失] 未检测到 `iPhone 17 Pro Max` 实拍引擎锚点")
        if not neg_part.strip():
            warnings.append("[限制清单缺失] 未检测到 `[硬性限制清单]` 或 `【L5 闸门】` 区")
        # 抖音侧：儿童出镜提醒
        if any_match(MINOR_WORDS, text):
            warnings.append(
                "[儿童出镜提醒] 抖音侧建议成人主导，儿童仅作生活场景自然出现"
            )

    # 协议 9：重力锚定（两个市场都必查）
    e3, w3 = scan_gravity_anchor(text, pos_part)
    errors.extend(e3)
    warnings.extend(w3)

    return errors, warnings


def main():
    p = argparse.ArgumentParser(
        description="Muse 电商提示词合规与一致性硬检（含 TikTok Shop US 2026-12）"
    )
    p.add_argument("--market", choices=["us", "cn"], required=True,
                   help="us=TikTok美区(含12项合规闸门), cn=中国抖音")
    p.add_argument("--file", help="UTF-8 提示词文件路径")
    p.add_argument("--text", help="直接传入提示词文本")
    args = p.parse_args()

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    elif args.text:
        text = args.text
    else:
        text = sys.stdin.read()

    errors, warnings = scan(text, args.market)
    print(f"=== Muse 电商提示词校验 ({args.market.upper()}) ===")
    if errors:
        print(f"拦截错误 ({len(errors)}):")
        for e in errors:
            print(f"  ✗ {e}")
    else:
        print("拦截错误: 0 ✓")

    if warnings:
        print(f"提醒 ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    else:
        print("提醒: 0 ✓")

    sys.exit(2 if errors else 0)


if __name__ == "__main__":
    main()
