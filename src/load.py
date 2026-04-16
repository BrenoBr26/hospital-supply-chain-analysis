import time
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.types import Date, Integer, Numeric, String, DateTime

from src.config import DATABASE_URL

TABLE_DTYPES: dict[str, dict[str, type]] = {
    "dados_financeiros": {
        "data": Date,
        "categoria_despesa": String(50),
        "valor": Numeric(12, 2),
        "descricao": String(100),
    },
    "dados_estoque": {
        "data": Date,
        "id_item": Integer,
        "tipo_item": String(50),
        "nome_item": String(100),
        "estoque_atual": Integer,
        "minimo_necessario": Integer,
        "capacidade_maxima": Integer,
        "custo_unitario": Numeric(12, 2),
        "uso_medio_por_dia": Integer,
        "prazo_reabastecimento": Integer,
        "id_fornecedor": String(10),
    },
    "dados_pacientes": {
        "id_paciente": String(10),
        "data_admissao": DateTime,
        "data_alta": DateTime,
        "diagnostico_principal": String(100),
        "procedimento_realizado": String(100),
        "tipo_quarto": String(50),
        "dias_leito": Integer,
        "suprimentos_utilizados": String(100),
        "equipamento_utilizado": String(100),
        "equipe_necessaria": String(100),
    },
    "dados_funcionarios": {
        "id_funcionario": String(10),
        "tipo_funcionario": String(50),
        "data_turno": DateTime,
        "hora_inicio_turno": String(20),
        "hora_fim_turno": String(20),
        "alocacao_atual": String(50),
        "horas_trabalhadas": Integer,
        "pacientes_atribuidos": Integer,
        "horas_extras": Integer,
    },
    "dados_fornecedores": {
        "id_fornecedor": String(10),
        "nome_fornecedor": String(100),
        "item_fornecido": String(100),
        "prazo_medio_entrega_dias": Integer,
        "custo_por_item": Numeric(12, 2),
        "data_ultimo_pedido": Date,
        "data_proxima_entrega": Date,
    },
}

PARSE_DATES: dict[str, list[str]] = {
    "dados_financeiros": ["data"],
    "dados_estoque": ["data"],
    "dados_pacientes": ["data_admissao", "data_alta"],
    "dados_funcionarios": ["data_turno"],
    "dados_fornecedores": ["data_ultimo_pedido", "data_proxima_entrega"],
}


def _wait_for_db(engine, retries: int = 10, delay: int = 3) -> None:
    for attempt in range(1, retries + 1):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return
        except Exception:
            print(f"  Aguardando PostgreSQL... (tentativa {attempt}/{retries})")
            time.sleep(delay)
    raise ConnectionError("Nao foi possivel conectar ao PostgreSQL.")


def load_to_postgres(translated_dir: Path) -> None:
    """Carrega os CSVs traduzidos no PostgreSQL."""
    engine = create_engine(DATABASE_URL)
    _wait_for_db(engine)

    for csv_file in sorted(translated_dir.glob("*.csv")):
        table_name = csv_file.stem
        date_cols = PARSE_DATES.get(table_name, [])
        df = pd.read_csv(csv_file, parse_dates=date_cols)

        dtypes = TABLE_DTYPES.get(table_name, {})
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False,
            dtype=dtypes,
        )
        print(f"  {table_name}: {len(df)} linhas carregadas")
