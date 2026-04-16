from pathlib import Path

import kagglehub

from src.config import KAGGLE_DATASET


def download_dataset() -> Path:
    """Baixa (ou usa cache) o dataset e retorna o diretorio com os CSVs."""
    path = kagglehub.dataset_download(KAGGLE_DATASET)
    return Path(path)
