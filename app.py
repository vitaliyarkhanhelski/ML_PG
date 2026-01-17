# import os
# import sys
# from pathlib import Path

# from kaggle.api.kaggle_api_extended import KaggleApi


# def ensure_kaggle_auth() -> KaggleApi:
#     kaggle_json = Path.home() / ".kaggle" / "kaggle.json"
#     has_env = bool(os.getenv("KAGGLE_USERNAME")) and bool(os.getenv("KAGGLE_KEY"))
#     has_file = kaggle_json.exists()

#     if not has_env and not has_file:
#         print(
#             "Brak konfiguracji Kaggle.\n"
#             "Utwórz plik ~/.kaggle/kaggle.json lub ustaw zmienne:\n"
#             "  export KAGGLE_USERNAME=twoj_login\n"
#             "  export KAGGLE_KEY=twoj_klucz_api\n"
#             "Instrukcja: https://github.com/Kaggle/kaggle-api/"
#         )
#         sys.exit(1)

#     api = KaggleApi()
#     api.authenticate()
#     return api


# if __name__ == "__main__":
#     ensure_kaggle_auth()
#     print("Kaggle API gotowe.")

import os
from kaggle.api.kaggle_api_extended import KaggleApi

# 1. Uwierzytelnienie i pobranie danych
api = KaggleApi()
api.authenticate()

# Nazwa datasetu na Kaggle: blastchar/telco-customer-churn
dataset_name = 'blastchar/telco-customer-churn'

print(f"Pobieranie datasetu: {dataset_name}...")
api.dataset_download_files(dataset_name, path='./data', unzip=True)
print("Pobrano i rozpakowano!")