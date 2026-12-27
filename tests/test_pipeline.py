from src.pipeline import build_dry_run_plan


def sample_config():
    return {
        "project": {"channel_handle": "@maladevigurukul"},
        "content": {
            "shorts_per_day": 2,
            "target_duration_seconds": 45,
            "subjects": ["maths", "science"],
        },
        "publishing": {
            "privacy_status": "unlisted",
            "require_human_review": True,
        },
    }


def test_dry_run_plan_has_expected_channel_and_schedule():
    plan = build_dry_run_plan(sample_config())
    assert plan["channel"] == "@maladevigurukul"
    assert plan["shorts_per_day"] == 2
    assert plan["target_duration_seconds"] == 45


def test_dry_run_requires_human_review_and_unlisted_upload():
    plan = build_dry_run_plan(sample_config())
    assert plan["privacy_status"] == "unlisted"
    assert plan["human_review_required"] is True


def test_fact_check_stage_is_in_pipeline():
    plan = build_dry_run_plan(sample_config())
    names = [stage["agent"] for stage in plan["stages"]]
    assert "fact_checker" in names
    assert names.index("fact_checker") > names.index("subject_teacher")
