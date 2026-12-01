"""QC & Human Approval Gates Standard (07_QC_APPROVAL_STANDARD).

Separates automated technical/visual QC from human aesthetic approval.
AI may only propose READY_FOR_HUMAN_REVIEW; only human users can set USER_APPROVED.
"""
import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

APPROVAL_GATES = {
    "G01": "Reference analysis",
    "G02": "Brand/content brief",
    "G03": "Art direction",
    "G04": "Layout/typography",
    "G05": "Assets/composition",
    "G06": "Lighting/color",
    "G07": "PSD/QC",
    "G08": "Final export",
}

QC_STATUSES = {"PASS", "FAIL", "WARNING", "NOT_TESTED", "NOT_APPLICABLE"}
SEVERITIES = {"BLOCKER", "MAJOR", "MINOR", "INFO"}
QC_CATEGORIES = ["Brand", "Content", "Typography", "Composition", "Image", "Technical"]


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def init_approval_gates(skip_gates: Optional[Dict[str, str]] = None) -> Dict[str, Dict[str, Any]]:
    """Initialize G01-G08 gates; skipped gates must include a reason."""
    skip_gates = skip_gates or {}
    gates: Dict[str, Dict[str, Any]] = {}
    for gid, desc in APPROVAL_GATES.items():
        if gid in skip_gates:
            gates[gid] = {
                "name": desc,
                "status": "SKIPPED",
                "reason": skip_gates[gid],
                "updated_at": _utc_now(),
            }
        else:
            gates[gid] = {
                "name": desc,
                "status": "PENDING_HUMAN_REVIEW",
                "reason": "",
                "updated_at": _utc_now(),
            }
    return gates


def propose_gate_ready(gates: Dict[str, Dict[str, Any]], gate_id: str, note: str = "") -> Dict[str, Dict[str, Any]]:
    """AI proposes READY_FOR_HUMAN_REVIEW (never USER_APPROVED)."""
    if gate_id not in gates:
        raise ValueError(f"Unknown gate_id: {gate_id}")
    gates[gate_id]["status"] = "READY_FOR_HUMAN_REVIEW"
    gates[gate_id]["note"] = note
    gates[gate_id]["updated_at"] = _utc_now()
    return gates


def record_human_approval(gates: Dict[str, Dict[str, Any]], gate_id: str, approved: bool, reviewer: str = "user", note: str = "") -> Dict[str, Dict[str, Any]]:
    """Record explicit human approval or rejection for a gate."""
    if gate_id not in gates:
        raise ValueError(f"Unknown gate_id: {gate_id}")
    gates[gate_id]["status"] = "USER_APPROVED" if approved else "CHANGES_REQUESTED"
    gates[gate_id]["reviewer"] = reviewer
    gates[gate_id]["note"] = note
    gates[gate_id]["updated_at"] = _utc_now()
    return gates


def create_qc_item(
    category: str,
    criterion: str,
    status: str,
    severity: str = "INFO",
    evidence: str = "",
    recommendation: str = "",
) -> Dict[str, Any]:
    if category not in QC_CATEGORIES:
        raise ValueError(f"Invalid category: {category}")
    if status not in QC_STATUSES:
        raise ValueError(f"Invalid status: {status}")
    if severity not in SEVERITIES:
        raise ValueError(f"Invalid severity: {severity}")
    return {
        "category": category,
        "criterion": criterion,
        "status": status,
        "severity": severity,
        "evidence": evidence,
        "recommendation": recommendation,
    }


def build_qc_report(
    project_id: str,
    version: str,
    target_file: str,
    items: List[Dict[str, Any]],
    environment: str = "AI_Design_Studio_V2",
    human_review_items: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Build structured QC report; blockers/failures prevent READY_FOR_HUMAN_REVIEW."""
    has_blocker = any(i["status"] == "FAIL" and i["severity"] == "BLOCKER" for i in items)
    has_fail = any(i["status"] == "FAIL" for i in items)
    overall = "FAIL" if (has_blocker or has_fail) else "READY_FOR_HUMAN_REVIEW"
    return {
        "schema": "ai_design_studio.qc_report.v1",
        "project_id": project_id,
        "version": version,
        "target_file": target_file,
        "environment": environment,
        "overall_status": overall,
        "items": items,
        "human_review_items": human_review_items or [],
        "generated_at": _utc_now(),
    }


def save_qc_report(report: Dict[str, Any], path: str) -> str:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    return path
