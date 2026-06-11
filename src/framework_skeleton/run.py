from pathlib import Path
from .contracts import assert_contract
from .provenance import ProvenanceRecord, save_record


def main():
    entrada = {"dataset": "dataset_raw_v1", "schema": "schema_v1"}
    assert_contract(entrada, ["dataset", "schema"])

    record = ProvenanceRecord(
        entidade_gerada="dataset_processado_v1",
        foi_derivada_de=[entrada["dataset"]],
        atividade="transformacao_exemplo",
        agente="framework_skeleton.run",
        modulo="M3_Transformacao",
        parametros={"normalizacao": True, "anonimizacao": True},
    )
    save_record(record, Path("outputs/proveniencia_execucao_exemplo.json"))
    print("Pipeline exemplo executado. Proveniência salva em outputs/proveniencia_execucao_exemplo.json")


if __name__ == "__main__":
    main()
