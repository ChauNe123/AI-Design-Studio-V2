"""Brand Profile & Project Input Standard (05_BRAND_AND_PROJECT_DATA_STANDARD).

Independent module: manages long-lived Brand Profiles separately from per-campaign
Project Briefs and Reference Briefs, marking missing specs as UNKNOWN rather than guessing.
"""
import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

UNKNOWN = "UNKNOWN"

PRIORITY_ORDER = [
    "official_brand_guideline",
    "user_project_requirements",
    "general_design_standard",
    "ai_creative_suggestion",
]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_brand_profile(
    brand_id: str,
    name: str,
    logo_assets: Optional[Dict[str, Any]] = None,
    clear_space: Any = UNKNOWN,
    minimum_size: Any = UNKNOWN,
    color_palette: Optional[Dict[str, Any]] = None,
    font_family: Any = UNKNOWN,
    font_weights: Optional[List[str]] = None,
    icon_style: Any = UNKNOWN,
    imagery_style: Any = UNKNOWN,
    graphic_motifs: Optional[List[str]] = None,
    brand_voice: Any = UNKNOWN,
    do_rules: Optional[List[str]] = None,
    dont_rules: Optional[List[str]] = None,
    guideline_source: Any = UNKNOWN,
    version: str = "1.0.0",
    approval_status: str = "DRAFT",
) -> Dict[str, Any]:
    """Create a normalized Brand Profile; unspecified fields default to UNKNOWN."""
    return {
        "schema": "ai_design_studio.brand_profile.v1",
        "brand_id": brand_id,
        "name": name,
        "logo_assets": logo_assets or {},
        "clear_space": clear_space,
        "minimum_size": minimum_size,
        "color_palette": color_palette or {},
        "font_family": font_family,
        "font_weights": font_weights if font_weights is not None else [UNKNOWN],
        "icon_style": icon_style,
        "imagery_style": imagery_style,
        "graphic_motifs": graphic_motifs or [],
        "brand_voice": brand_voice,
        "do_rules": do_rules or [],
        "dont_rules": dont_rules or [],
        "guideline_source": guideline_source,
        "version": version,
        "approval_status": approval_status,
        "updated_at": _utc_now(),
    }


def create_project_brief(
    project_id: str,
    brand_id: str,
    project_name: str,
    communication_goal: str,
    target_audience: Any = UNKNOWN,
    channel: Any = UNKNOWN,
    canvas: Optional[Dict[str, Any]] = None,
    primary_message: str = "",
    supporting_messages: Optional[List[str]] = None,
    immutable_content: Optional[List[str]] = None,
    cta: str = "",
    references: Optional[List[Dict[str, Any]]] = None,
    creative_requirements: Optional[List[str]] = None,
    prohibitions: Optional[List[str]] = None,
    output_format: str = "PSD",
    approval_workflow: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Create a per-campaign Project Brief separated from Brand Profile."""
    return {
        "schema": "ai_design_studio.project_brief.v1",
        "project_id": project_id,
        "brand_id": brand_id,
        "project_name": project_name,
        "communication_goal": communication_goal,
        "target_audience": target_audience,
        "channel": channel,
        "canvas": canvas or {"width": UNKNOWN, "height": UNKNOWN, "unit": "px"},
        "primary_message": primary_message,
        "supporting_messages": supporting_messages or [],
        "immutable_content": immutable_content or [],
        "cta": cta,
        "references": references or [],
        "creative_requirements": creative_requirements or [],
        "prohibitions": prohibitions or [],
        "output_format": output_format,
        "approval_workflow": approval_workflow or ["G01", "G02", "G03", "G04", "G05", "G06", "G07", "G08"],
        "created_at": _utc_now(),
    }


def create_reference_brief(
    ref_id: str,
    file_path: str,
    role: str,
    learn_aspects: Optional[List[str]] = None,
    do_not_copy: Optional[List[str]] = None,
    analysis: Optional[Dict[str, Any]] = None,
    confidence: str = UNKNOWN,
) -> Dict[str, Any]:
    """Create a structured Reference Brief specifying what to learn vs not copy."""
    return {
        "ref_id": ref_id,
        "file_path": file_path,
        "role": role,
        "learn_aspects": learn_aspects or [],
        "do_not_copy": do_not_copy or [],
        "analysis": analysis or {},
        "confidence": confidence,
    }


def detect_brand_conflicts(
    brand_profile: Dict[str, Any],
    project_brief: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Detect potential conflicts between Project Brief and official Brand Profile."""
    conflicts: List[Dict[str, Any]] = []
    donts = [d.lower() for d in brand_profile.get("dont_rules", [])]
    reqs = project_brief.get("creative_requirements", [])
    for req in reqs:
        req_l = req.lower()
        for d in donts:
            if d and d in req_l:
                conflicts.append({
                    "type": "BRAND_DONT_VIOLATION",
                    "rule": d,
                    "project_requirement": req,
                    "priority_winner": PRIORITY_ORDER[0],
                    "requires_human_approval": True,
                })
    return conflicts


def save_json(data: Dict[str, Any], path: str) -> str:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return path


def load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _default_brands_dir() -> str:
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(root, "knowledge", "brands")


def load_all_brands(brands_dir: Optional[str] = None) -> List[Dict[str, Any]]:
    """Load all brand profile JSON files from knowledge/brands/."""
    bdir = brands_dir or _default_brands_dir()
    if not os.path.isdir(bdir):
        return []
    brands = []
    for fn in sorted(os.listdir(bdir)):
        if fn.endswith(".json"):
            try:
                brands.append(load_json(os.path.join(bdir, fn)))
            except Exception:
                continue
    return brands


def _parse_color_to_rgb(c: Any) -> Optional[tuple]:
    if isinstance(c, (list, tuple)) and len(c) >= 3:
        return (int(c[0]), int(c[1]), int(c[2]))
    if isinstance(c, str):
        hx = c.strip().lstrip("#")
        if len(hx) == 6:
            return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))
    return None


def _rgb_to_hsv_cv(rgb: tuple) -> tuple:
    import cv2
    import numpy as np
    arr = np.array([[[rgb[0], rgb[1], rgb[2]]]], dtype=np.uint8)
    hsv = cv2.cvtColor(arr, cv2.COLOR_RGB2HSV)[0, 0]
    return int(hsv[0]), int(hsv[1]), int(hsv[2])


def detect_brand_from_colors(
    colors: List[Any],
    brands_dir: Optional[str] = None,
) -> Dict[str, Any]:
    """Detect brand profile from a list of hex strings or (R,G,B) tuples using palette + HSV signature."""
    parsed = [(c, _parse_color_to_rgb(c)) for c in (colors or [])]
    parsed = [(raw, rgb) for raw, rgb in parsed if rgb is not None]
    if not parsed:
        return {"brand_id": UNKNOWN, "confidence_score": 0.0, "matched_colors": []}

    best = {"brand_id": UNKNOWN, "confidence_score": 0.0, "matched_colors": []}
    for b in load_all_brands(brands_dir):
        bid = b.get("brand_id", UNKNOWN)
        pal = b.get("color_palette") or {}
        pal_rgbs = {k: _parse_color_to_rgb(v) for k, v in pal.items() if _parse_color_to_rgb(v) is not None}
        sig = b.get("color_signature_hsv") or {}

        score = 0.0
        matched = []
        has_accent_sig = False
        for raw, rgb in parsed:
            # Check HSV signature (e.g. SafeDrive neon green #00FF76)
            if sig:
                h, s, v = _rgb_to_hsv_cv(rgb)
                if (
                    int(sig.get("h_min", 0)) <= h <= int(sig.get("h_max", 180))
                    and s >= int(sig.get("s_min", 100))
                    and v >= int(sig.get("v_min", 100))
                ):
                    has_accent_sig = True
                    score += 0.65
                    matched.append(str(raw))
                    continue
            for p_name, p_rgb in pal_rgbs.items():
                dist = sum(abs(rgb[i] - p_rgb[i]) for i in range(3))
                if dist <= 45:
                    score += 0.55 if "accent" in p_name else 0.22
                    matched.append(str(raw))
                    break

        if has_accent_sig or score >= 0.70:
            conf = round(min(1.0, score), 2)
            if conf > best["confidence_score"]:
                best = {
                    "brand_id": bid,
                    "brand_name": b.get("brand_name") or b.get("name", bid),
                    "confidence_score": conf,
                    "matched_colors": matched,
                }
    return best


def detect_brand_from_image(
    image_path: str,
    brands_dir: Optional[str] = None,
) -> Dict[str, Any]:
    """Detect brand from an image by checking HSV accent signature coverage and dominant colors."""
    import cv2
    import numpy as np
    if not image_path or not os.path.exists(image_path):
        return {"brand_id": UNKNOWN, "confidence_score": 0.0, "matched_colors": []}
    data = np.fromfile(image_path, dtype=np.uint8)
    bgr = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if bgr is None:
        return {"brand_id": UNKNOWN, "confidence_score": 0.0, "matched_colors": []}

    small = cv2.resize(bgr, (160, 160), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

    best = {"brand_id": UNKNOWN, "confidence_score": 0.0, "matched_colors": []}
    for b in load_all_brands(brands_dir):
        sig = b.get("color_signature_hsv") or {}
        if not sig:
            continue
        hit = (
            (hsv[:, :, 0] >= int(sig.get("h_min", 66)))
            & (hsv[:, :, 0] <= int(sig.get("h_max", 82)))
            & (hsv[:, :, 1] >= int(sig.get("s_min", 140)))
            & (hsv[:, :, 2] >= int(sig.get("v_min", 140)))
        )
        pct = float(np.mean(hit)) * 100.0
        if pct >= 1.2:
            dark_pct = float(np.mean(hsv[:, :, 2] < 55)) * 100.0
            light_pct = float(np.mean((hsv[:, :, 1] < 35) & (hsv[:, :, 2] > 205))) * 100.0
            conf = round(min(1.0, 0.60 + min(0.25, pct / 20.0) + (0.15 if (dark_pct > 5 or light_pct > 5) else 0.0)), 2)
            if conf > best["confidence_score"]:
                best = {
                    "brand_id": b.get("brand_id", UNKNOWN),
                    "brand_name": b.get("brand_name") or b.get("name", ""),
                    "confidence_score": conf,
                    "accent_coverage_pct": round(pct, 2),
                    "matched_colors": [b.get("color_palette", {}).get("accent_primary", "#00FF76")],
                }
    if best["brand_id"] != UNKNOWN:
        return best

    # Fallback: quantized dominant RGBs
    pixels = rgb.reshape(-1, 3)[::16]
    dom = [tuple(int(v) for v in px) for px in pixels[:24]]
    return detect_brand_from_colors(dom, brands_dir=brands_dir)


def select_best_logo(
    brand_id: str,
    bg_luminance: float = 25.0,
    slot_aspect_ratio: Any = "auto",
    prefer_transparent: bool = True,
    brands_dir: Optional[str] = None,
) -> Optional[Dict[str, Any]]:
    """Select the optimal brand logo variant based on background luminance, slot aspect ratio, and transparency."""
    bdir = brands_dir or _default_brands_dir()
    bpath = os.path.join(bdir, f"{brand_id}.json")
    if not os.path.exists(bpath):
        return None
    profile = load_json(bpath)
    catalog = profile.get("logo_catalog") or []
    if not catalog:
        return None

    is_dark_bg = float(bg_luminance) < 128.0
    if isinstance(slot_aspect_ratio, (int, float)):
        ar_val = float(slot_aspect_ratio)
        slot_kind = "square" if 0.75 <= ar_val <= 1.35 else ("horizontal" if ar_val > 1.35 else "vertical")
    else:
        s = str(slot_aspect_ratio or "auto").lower().strip()
        slot_kind = s if s in ("square", "horizontal", "vertical", "icon_app") else "auto"

    best_entry = None
    best_score = -1e9
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    for item in catalog:
        ltype = item.get("layout_type", "")
        if ltype == "decor_ribbon":
            continue
        score = 0.0
        rec_bg = item.get("recommended_bg", "any_bg")
        if is_dark_bg:
            if rec_bg == "dark_bg":
                score += 50.0
            elif rec_bg == "any_bg":
                score += 35.0
            else:
                score -= 40.0
        else:
            if rec_bg == "light_bg":
                score += 50.0
            elif rec_bg == "any_bg":
                score += 35.0
            else:
                score -= 40.0

        if slot_kind in ("square", "icon_app"):
            if ltype == "icon_app":
                score += 45.0
            elif ltype == "logo_vertical":
                score += 25.0
        elif slot_kind == "horizontal":
            if ltype == "logo_horizontal":
                score += 45.0
        elif slot_kind == "vertical":
            if ltype == "logo_vertical":
                score += 45.0
            elif ltype == "icon_app":
                score += 20.0
        else:
            if ltype == "logo_horizontal":
                score += 15.0

        if prefer_transparent and item.get("has_transparency"):
            score += 15.0
        if item.get("dominant_colors") and "#00FF76" in item["dominant_colors"]:
            score += 5.0

        if score > best_score:
            best_score = score
            best_entry = dict(item)
            best_entry["abs_path"] = os.path.join(root, item["path"].replace("/", os.sep))

    return best_entry
