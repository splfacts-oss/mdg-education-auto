"""Initial agent pipeline; integrations are added in later stages."""
from typing import Any


PIPELINE_STAGES = [
    ("trend_hunter", "Research current education topics and retain dated source URLs"),
    ("seo_intelligence", "Research search intent and prepare accurate metadata"),
    ("subject_teacher", "Create a short, level-appropriate bilingual lesson script"),
    ("fact_checker", "Verify facts, formulas, dates, and worked calculations"),
    ("visual_agent", "Plan diagrams, animations, graphs, and image assets"),
    ("voice_language", "Prepare Hindi-English narration and captions"),
    ("video_editor_qc", "Assemble the Short and check timing, audio, and readability"),
    ("thumbnail_finalizer", "Prepare a clear thumbnail and final metadata"),
    ("publishing_analytics", "Upload as Unlisted and record performance after review"),
]


def build_dry_run_plan(config: dict[str, Any]) -> dict[str, Any]:
    """Return a plan only. This function does not call APIs or upload anything."""
    content = config["content"]
    publishing = config["publishing"]
    return {
        "channel": config["project"].get("channel_handle", "not-set"),
        "shorts_per_day": content.get("shorts_per_day", 1),
        "target_duration_seconds": content.get("target_duration_seconds", 45),
        "subjects": content.get("subjects", []),
        "privacy_status": publishing.get("privacy_status", "unlisted"),
        "human_review_required": publishing.get("require_human_review", True),
        "stages": [
            {"agent": name, "task": task} for name, task in PIPELINE_STAGES
        ],
        "mode": "dry-run",
    }
