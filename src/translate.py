from pathlib import Path

import pandas as pd

from src.mappings import CATEGORICAL_COLUMNS, COLUMN_NAMES, FILE_NAME_MAP, VALUES


def translate_csvs(source_dir: Path, target_dir: Path) -> list[Path]:
    """Traduz os CSVs de EN para PT-BR e salva no diretorio de destino."""
    target_dir.mkdir(parents=True, exist_ok=True)
    output_files: list[Path] = []

    for original_name, translated_name in FILE_NAME_MAP.items():
        source_path = source_dir / original_name
        df = pd.read_csv(source_path)

        for col in CATEGORICAL_COLUMNS.get(original_name, []):
            df[col] = df[col].replace(VALUES)

        df = df.rename(columns=COLUMN_NAMES)

        target_path = target_dir / translated_name
        df.to_csv(target_path, index=False)
        output_files.append(target_path)
        print(f"  {original_name} -> {translated_name} ({len(df)} linhas)")

    return output_files
