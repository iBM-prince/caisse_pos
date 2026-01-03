# views.py
# Contient les classes qui créent les interfaces Tkinter basiques.

import tkinter as tk
from tkinter import ttk
from typing import List, Callable, Optional
from .models import Product, CartItem


class ProductsView(ttk.Frame):
    """Zone de gestion des produits."""

    def __init__(
        self,
        master,
        on_add_product: Callable[[str, str, str, Optional[str]], None],
    ):
        super().__init__(master)

        self.on_add_product = on_add_product

        # Variables pour les champs
        self.name_var = tk.StringVar()
        self.price_var = tk.StringVar()
        self.quantity_var = tk.StringVar()
        self.image_path_var = tk.StringVar()

        # Titre
        tk.Label(self, text="Produits", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, pady=5)

        # Champs de saisie
        tk.Label(self, text="Nom :").grid(row=1, column=0, sticky="e")
        tk.Entry(self, textvariable=self.name_var, width=20).grid(row=1, column=1, padx=5, pady=2)

        tk.Label(self, text="Prix :").grid(row=2, column=0, sticky="e")
        tk.Entry(self, textvariable=self.price_var, width=20).grid(row=2, column=1, padx=5, pady=2)

        tk.Label(self, text="Quantité :").grid(row=3, column=0, sticky="e")
        tk.Entry(self, textvariable=self.quantity_var, width=20).grid(row=3, column=1, padx=5, pady=2)

        tk.Label(self, text="Image (nom fichier) :").grid(row=4, column=0, sticky="e")
        tk.Entry(self, textvariable=self.image_path_var, width=20).grid(row=4, column=1, padx=5, pady=2)

        # Bouton d'ajout
        tk.Button(self, text="Ajouter le produit", command=self._on_add_clicked).grid(
            row=5, column=0, columnspan=2, pady=5
        )

        # Liste des produits (simple Listbox)
        tk.Label(self, text="Liste des produits :").grid(row=6, column=0, columnspan=2, pady=(10, 2))
        self.products_listbox = tk.Listbox(self, width=40, height=10)
        self.products_listbox.grid(row=7, column=0, columnspan=2, pady=5)

    def _on_add_clicked(self):
        """Récupère les valeurs et appelle la fonction de callback."""
        name = self.name_var.get()
        price = self.price_var.get()
        quantity = self.quantity_var.get()
        image_path = self.image_path_var.get() or None

        self.on_add_product(name, price, quantity, image_path)

    def update_products(self, products: List[Product]):
        """Met à jour l'affichage de la liste des produits."""
        self.products_listbox.delete(0, tk.END)
        for p in products:
            text = f"{p.id} - {p.name} | {p.price:.2f} € | stock: {p.quantity}"
            self.products_listbox.insert(tk.END, text)


class SalesView(ttk.Frame):
    """Zone de caisse / vente simple."""

    def __init__(
        self,
        master,
        on_add_to_cart: Callable[[int], None],
        on_process_payment: Callable[[str], None],
    ):
        super().__init__(master)

        self.on_add_to_cart = on_add_to_cart
        self.on_process_payment = on_process_payment

        self.selected_product_id = None

        # Titre
        tk.Label(self, text="Caisse", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=2, pady=5)

        # Liste produits pour la vente
        tk.Label(self, text="Produits :").grid(row=1, column=0, columnspan=2)
        self.products_listbox = tk.Listbox(self, width=40, height=8)
        self.products_listbox.grid(row=2, column=0, columnspan=2, pady=5)
        self.products_listbox.bind("<<ListboxSelect>>", self._on_product_selected)

        tk.Button(self, text="Ajouter au panier", command=self._on_add_to_cart_clicked).grid(
            row=3, column=0, columnspan=2, pady=5
        )

        # Panier
        tk.Label(self, text="Panier :").grid(row=4, column=0, columnspan=2, pady=(10, 2))
        self.cart_listbox = tk.Listbox(self, width=40, height=8)
        self.cart_listbox.grid(row=5, column=0, columnspan=2, pady=5)

        # Total
        tk.Label(self, text="Total :").grid(row=6, column=0, sticky="e")
        self.total_var = tk.StringVar(value="0.00")
        tk.Label(self, textvariable=self.total_var).grid(row=6, column=1, sticky="w")

        # Paiement
        tk.Label(self, text="Montant donné :").grid(row=7, column=0, sticky="e")
        self.paid_var = tk.StringVar()
        tk.Entry(self, textvariable=self.paid_var, width=20).grid(row=7, column=1, pady=2, sticky="w")

        tk.Button(self, text="Payer", command=self._on_pay_clicked).grid(row=8, column=0, columnspan=2, pady=5)

        # Message
        self.message_var = tk.StringVar()
        tk.Label(self, textvariable=self.message_var, fg="blue").grid(row=9, column=0, columnspan=2)

    def _on_product_selected(self, event):
        """Retient l'id du produit sélectionné."""
        selection = self.products_listbox.curselection()
        if not selection:
            self.selected_product_id = None
            return
        # On stocke l'indice, le contrôleur traduirait en id si besoin
        index = selection[0]
        self.selected_product_id = index  # simplification : on passera l'indice

    def _on_add_to_cart_clicked(self):
        """Appelle le callback d'ajout au panier."""
        if self.selected_product_id is None:
            return
        self.on_add_to_cart(self.selected_product_id)

    def _on_pay_clicked(self):
        """Appelle le callback de paiement."""
        paid_text = self.paid_var.get()
        self.on_process_payment(paid_text)

    def update_products(self, products: List[Product]):
        """Met à jour la liste des produits disponibles pour la vente."""
        self.products_listbox.delete(0, tk.END)
        for p in products:
            text = f"{p.id} - {p.name} ({p.price:.2f} € | stock: {p.quantity})"
            self.products_listbox.insert(tk.END, text)

    def update_cart(self, items: List[CartItem], total: float):
        """Met à jour l'affichage du panier et du total."""
        self.cart_listbox.delete(0, tk.END)
        for item in items:
            line = f"{item.product.name} x{item.quantity} = {item.line_total():.2f} €"
            self.cart_listbox.insert(tk.END, line)
        self.total_var.set(f"{total:.2f}")
        self.message_var.set("")
        self.paid_var.set("")
