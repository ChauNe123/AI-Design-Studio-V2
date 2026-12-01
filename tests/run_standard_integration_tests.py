"""Integration tests for the additive standard modules:
- core.brand_profile
- core.design_pipeline
- core.qc_approval
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.brand_profile import (
    UNKNOWN,
    create_brand_profile,
    create_project_brief,
    create_reference_brief,
    detect_brand_conflicts,
)
from core.design_pipeline import (
    PIPELINE_STAGES,
    advance_stage,
    analyze_content,
    create_art_direction,
    init_project_manifest,
)
from core.qc_approval import (
    build_qc_report,
    create_qc_item,
    init_approval_gates,
    propose_gate_ready,
    record_human_approval,
)


def test_brand_profile_and_brief():
    bp = create_brand_profile(
        brand_id="safe_drive",
        name="Safe Drive",
        color_palette={"primary": ["black", "bright_green", "white"]},
        font_family="Poppins",
        dont_rules=["do not use red background"],
    )
    assert bp["clear_space"] == UNKNOWN
    assert bp["minimum_size"] == UNKNOWN
    assert bp["font_weights"] == [UNKNOWN]

    ref = create_reference_brief(
        ref_id="ref_01",
        file_path="refs/sample.png",
        role="typography_only",
        learn_aspects=["typography", "hierarchy"],
        do_not_copy=["subject", "color"],
    )
    assert ref["ref_id"] == "ref_01"

    brief = create_project_brief(
        project_id="proj_001",
        brand_id="safe_drive",
        project_name="Safe Drive Launch",
        communication_goal="Announce new feature",
        creative_requirements=["Do not use red background? Wait: use red background"],
    )
    conflicts = detect_brand_conflicts(bp, brief)
    assert len(conflicts) == 1
    assert conflicts[0]["requires_human_approval"] is True


def test_design_pipeline_and_manifest():
    with tempfile.TemporaryDirectory() as tmp:
        manifest = init_project_manifest(tmp, "proj_001", "safe_drive", {"project_name": "Test"})
        assert os.path.exists(os.path.join(tmp, "project_manifest.json"))
        assert manifest["current_stage"] == PIPELINE_STAGES[0]

        content = analyze_content(
            headline="AN TOÀN MỌI HÀNH TRÌNH",
            primary_message="Safe Drive App",
            cta="Tải ngay",
            caption_only="Hashtags and long post body",
        )
        assert content["artwork_copy"]["headline"] == "AN TOÀN MỌI HÀNH TRÌNH"
        assert "caption_only" in content

        art = create_art_direction(
            goal="Awareness",
            audience="Drivers",
            key_message="Safe Drive",
            mood="Clean & Modern",
            concept="Minimalist shield",
        )
        assert art["concept"] == "Minimalist shield"

        manifest = advance_stage(manifest, PIPELINE_STAGES[0], PIPELINE_STAGES[1], project_dir=tmp)
        assert PIPELINE_STAGES[0] in manifest["completed_stages"]
        assert manifest["current_stage"] == PIPELINE_STAGES[1]


def test_qc_and_approval_gates():
    gates = init_approval_gates(skip_gates={"G06": "No custom lighting needed"})
    assert gates["G06"]["status"] == "SKIPPED"
    assert gates["G01"]["status"] == "PENDING_HUMAN_REVIEW"

    propose_gate_ready(gates, "G01", note="Reference analyzed")
    assert gates["G01"]["status"] == "READY_FOR_HUMAN_REVIEW"

    record_human_approval(gates, "G01", approved=True, reviewer="user")
    assert gates["G01"]["status"] == "USER_APPROVED"

    items = [
        create_qc_item("Technical", "PSD opens cleanly", "PASS", "INFO"),
        create_qc_item("Brand", "Logo clear space", "WARNING", "MINOR", recommendation="Verify clear space"),
    ]
    report = build_qc_report("proj_001", "v001", "exports/out.psd", items)
    assert report["overall_status"] == "READY_FOR_HUMAN_REVIEW"


if __name__ == "__main__":
    test_brand_profile_and_brief()
    test_design_pipeline_and_manifest()
    test_qc_and_approval_gates()
    print("[PASS] ALL STANDARD INTEGRATION TESTS PASSED (3/3)")
