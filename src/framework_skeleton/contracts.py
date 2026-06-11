def validate_required_fields(payload: dict, required: list[str]) -> list[str]:
    """Retorna a lista de campos ausentes."""
    return [field for field in required if field not in payload or payload[field] is None]


def assert_contract(payload: dict, required: list[str]) -> None:
    missing = validate_required_fields(payload, required)
    if missing:
        raise ValueError(f"Campos obrigatórios ausentes: {missing}")
