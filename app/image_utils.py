# image_utils.py
# Fonctions simples pour charger une image avec Pillow.

import os
from typing import Optional
from PIL import Image, ImageTk  # Pillow pour les images. [web:5][web:46][web:52]

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")


def ensure_images_dir() -> None:
    """Crée le dossier images si besoin."""
    os.makedirs(IMAGES_DIR, exist_ok=True)


def load_image_for_label(image_path: Optional[str], size=(80, 80)):
    """
    Charge une image et renvoie un objet PhotoImage.
    Si le chemin est None ou invalide, renvoie None.
    """
    if not image_path:
        return None

    # Si on a juste le nom de fichier, on le cherche dans assets/images
    full_path = image_path
    if not os.path.isabs(full_path):
        full_path = os.path.join(IMAGES_DIR, image_path)

    if not os.path.exists(full_path):
        return None

    img = Image.open(full_path)
    img.thumbnail(size)  # Redimension simple pour l'aperçu. [web:5][web:46][web:48]
    return ImageTk.PhotoImage(img)
