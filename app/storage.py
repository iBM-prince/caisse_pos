# storage.py
# Gère la lecture/écriture des fichiers JSON.

import json
import os
from typing import List

# Répertoires
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
SALES_FILE = os.path.join(DATA_DIR, "sales.json")


def ensure_data_files() -> None:
    """Crée les fichiers JSON s'ils n'existent pas."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)


def load_products() -> List[dict]:
    """Charge la liste des produits depuis le JSON."""
    try:
        with open(PRODUCTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_products(data: List[dict]) -> None:
    """Sauvegarde la liste des produits dans le JSON."""
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def load_sales() -> List[dict]:
    """Charge la liste des ventes."""
    try:
        with open(SALES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_sales(data: List[dict]) -> None:
    """Sauvegarde la liste des ventes."""
    with open(SALES_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
