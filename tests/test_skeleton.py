from src.framework_skeleton.contracts import validate_required_fields


def test_validate_required_fields():
    payload = {"dataset": "d1"}
    missing = validate_required_fields(payload, ["dataset", "schema"])
    assert missing == ["schema"]
