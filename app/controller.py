# controller.py
# Contient la fenêtre principale et la logique simple.

import tkinter as tk
from tkinter import messagebox

from .models import Inventory, Cart, Sale
from .storage import (
    ensure_data_files,
    load_products,
    save_products,
    load_sales,
    save_sales,
)
from .image_utils import ensure_images_dir
from .views import ProductsView, SalesView


class App(tk.Tk):
    """Fenêtre principale très simple."""

    def __init__(self):
        super().__init__()

        self.title("Logiciel de caisse simple")
        self.geometry("800x400")

        # Prépare les dossiers / fichiers
        ensure_data_files()
        ensure_images_dir()

        # Modèles
        self.inventory = Inventory()
        self.cart = Cart()
        self.sales_history = load_sales()

        # Charge les produits depuis le JSON
        products_data = load_products()
        self.inventory.load_from_list(products_data)

        # Interface : deux zones côte à côte
        self.products_view = ProductsView(
            self,
            on_add_product=self.handle_add_product,
        )
        self.products_view.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.sales_view = SalesView(
            self,
            on_add_to_cart=self.handle_add_to_cart,
            on_process_payment=self.handle_payment,
        )
        self.sales_view.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # Affichage initial
        self.refresh_views()

    # ---------------------------
    # Gestion des produits
    # ---------------------------
    def handle_add_product(self, name: str, price_text: str, quantity_text: str, image_path):
        """Ajoute un produit après validation simple."""
        name = name.strip()
        if not name:
            messagebox.showerror("Erreur", "Le nom du produit est obligatoire.")
            return

        try:
            price = float(price_text.replace(",", "."))
        except ValueError:
            messagebox.showerror("Erreur", "Le prix doit être un nombre.")
            return

        try:
            quantity = int(quantity_text)
        except ValueError:
            messagebox.showerror("Erreur", "La quantité doit être un entier.")
            return

        self.inventory.add_product(name, price, quantity, image_path)
        # Sauvegarde dans le fichier
        save_products(self.inventory.to_list())
        self.refresh_views()

    # ---------------------------
    # Gestion des ventes
    # ---------------------------
    def handle_add_to_cart(self, product_index: int):
        """Ajoute 1 unité du produit sélectionné au panier."""
        if product_index < 0 or product_index >= len(self.inventory.products):
            return
        product = self.inventory.products[product_index]

        if product.quantity <= 0:
            messagebox.showwarning("Stock", "Stock insuffisant pour ce produit.")
            return

        self.cart.add_product(product)
        self.refresh_views()

    def handle_payment(self, paid_text: str):
        """Simule le paiement."""
        total = self.cart.total()
        if total <= 0:
            messagebox.showwarning("Caisse", "Le panier est vide.")
            return

        try:
            paid = float(paid_text.replace(",", "."))
        except ValueError:
            messagebox.showerror("Erreur", "Le montant donné doit être un nombre.")
            return

        if paid < total:
            messagebox.showwarning("Caisse", "Montant donné insuffisant.")
            return

        # Mise à jour du stock (décrémente pour chaque item du panier)
        for item in self.cart.items:
            item.product.quantity -= item.quantity

        change = paid - total

        # Enregistre la vente
        sale = Sale(self.cart.items, total, paid, change)
        self.sales_history.append(sale.to_dict())
        save_sales(self.sales_history)

        # Sauvegarde les produits mis à jour
        save_products(self.inventory.to_list())

        # Vide le panier
        self.cart.clear()
        self.refresh_views()

        messagebox.showinfo(
            "Paiement",
            f"Total : {total:.2f} €\n"
            f"Donné : {paid:.2f} €\n"
            f"Monnaie : {change:.2f} €",
        )

    # ---------------------------
    # Rafraîchissement
    # ---------------------------
    def refresh_views(self):
        """Met à jour les deux vues."""
        self.products_view.update_products(self.inventory.products)
        self.sales_view.update_products(self.inventory.products)
        self.sales_view.update_cart(self.cart.items, self.cart.total())
