from src.config import TRANSLATED_DIR
from src.download import download_dataset
from src.translate import translate_csvs
from src.load import load_to_postgres


def main():
    print("=== 1/3 Baixando dataset do Kaggle ===")
    source_dir = download_dataset()

    print("=== 2/3 Traduzindo CSVs (EN -> PT-BR) ===")
    translate_csvs(source_dir, TRANSLATED_DIR)

    print("=== 3/3 Carregando no PostgreSQL ===")
    load_to_postgres(TRANSLATED_DIR)

    print("Pipeline concluido com sucesso!")


if __name__ == "__main__":
    main()
