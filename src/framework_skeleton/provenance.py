from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
import json

@dataclass
class ProvenanceRecord:
    entidade_gerada: str
    foi_derivada_de: list[str]
    atividade: str
    agente: str
    modulo: str
    parametros: dict
    versao_codigo: str = "dev"
    status: str = "concluido"
    timestamp: str = ""

    def to_dict(self) -> dict:
        data = asdict(self)
        data["timestamp"] = self.timestamp or datetime.utcnow().isoformat()
        return data


def save_record(record: ProvenanceRecord, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
