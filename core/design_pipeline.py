"""Design Pipeline Orchestrator (03_QUY_TRINH_DESIGN_PIPELINE & 02_CHUAN_TO_CHUC_FILE).

Additive orchestration layer: coordinates the 12-stage design pipeline, project manifest,
content separation, art direction, and approval gates without replacing Mode A/B/C/D.
"""
import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

PTS_SKILLS_INDEX = "knowledge/skills/SKILLS_INDEX.md"

PIPELINE_STAGES = [
    "01_PROJECT_INITIALIZATION",
    "02_REFERENCE_ANALYSIS",
    "03_BRAND_ANALYSIS",
    "04_CONTENT_ANALYSIS",
    "05_ART_DIRECTION",
    "06_LAYOUT_TYPOGRAPHY_PLAN",
    "07_HUMAN_APPROVAL_PRE_BUILD",
    "08_ASSET_PREPARATION",
    "09_COMPOSITION_LIGHTING",
    "10_PHOTOSHOP_DOCUMENT_BUILD",
    "11_TECHNICAL_VISUAL_QC",
    "12_HUMAN_APPROVAL_FINAL_EXPORT",
]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def init_project_manifest(
    project_dir: str,
    project_id: str,
    brand_id: str,
    brief: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Initialize or update project_manifest.json in project_dir without altering existing files."""
    os.makedirs(project_dir, exist_ok=True)
    manifest_path = os.path.join(project_dir, "project_manifest.json")
    manifest = {
        "schema": "ai_design_studio.manifest.v1",
        "project_id": project_id,
        "brand_id": brand_id,
        "current_stage": PIPELINE_STAGES[0],
        "completed_stages": [],
        "skipped_stages": {},
        "artifacts": {
            "skills_index": PTS_SKILLS_INDEX,
            "brand_profile": None,
            "project_brief": None,
            "reference_analyses": [],
            "content_plan": None,
            "art_direction": None,
            "qc_report": None,
            "psd_output": None,
        },
        "brief_summary": {
            "project_name": (brief or {}).get("project_name", ""),
            "channel": (brief or {}).get("channel", "UNKNOWN"),
            "output_format": (brief or {}).get("output_format", "PSD"),
        },
        "updated_at": _utc_now(),
    }
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    return manifest


def analyze_content(
    headline: str = "",
    primary_message: str = "",
    supporting_message: str = "",
    body_copy: str = "",
    proof_details: Optional[List[str]] = None,
    cta: str = "",
    brand_signature: str = "",
    caption_only: str = "",
) -> Dict[str, Any]:
    """Separate artwork copy from caption-only content (Stage 04)."""
    return {
        "artwork_copy": {
            "primary_message": primary_message,
            "headline": headline,
            "supporting_message": supporting_message,
            "body_copy": body_copy,
            "proof_details": proof_details or [],
            "cta": cta,
            "brand_signature": brand_signature,
        },
        "caption_only": caption_only,
        "rule": "Do not place caption_only onto artwork by default; do not invent unprovided claims.",
    }


def create_art_direction(
    goal: str,
    audience: str,
    key_message: str,
    mood: str,
    concept: str,
    visual_metaphor: str = "NONE",
    composition_direction: str = "",
    typography_direction: str = "",
    color_direction: str = "",
    asset_direction: str = "",
    lighting_direction: str = "",
) -> Dict[str, Any]:
    """Create structured Art Direction brief (Stage 05)."""
    return {
        "schema": "ai_design_studio.art_direction.v1",
        "goal": goal,
        "audience": audience,
        "key_message": key_message,
        "mood": mood,
        "concept": concept,
        "visual_metaphor": visual_metaphor,
        "composition_direction": composition_direction,
        "typography_direction": typography_direction,
        "color_direction": color_direction,
        "asset_direction": asset_direction,
        "lighting_direction": lighting_direction,
        "created_at": _utc_now(),
    }


def advance_stage(
    manifest: Dict[str, Any],
    completed_stage: str,
    next_stage: Optional[str] = None,
    project_dir: Optional[str] = None,
) -> Dict[str, Any]:
    """Record stage completion in manifest and optionally persist to disk."""
    if completed_stage not in manifest["completed_stages"]:
        manifest["completed_stages"].append(completed_stage)
    if next_stage:
        manifest["current_stage"] = next_stage
    manifest["updated_at"] = _utc_now()
    if project_dir:
        manifest_path = os.path.join(project_dir, "project_manifest.json")
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
    return manifest
