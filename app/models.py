# models.py
# Contient les classes simples pour les produits, le panier et les ventes.

from typing import List, Optional
import datetime


class Product:
    """Représente un produit simple."""

    def __init__(self, pid: int, name: str, price: float, quantity: int, image_path: Optional[str] = None):
        self.id = pid
        self.name = name
        self.price = price
        self.quantity = quantity
        self.image_path = image_path


class CartItem:
    """Représente une ligne de panier."""

    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity

    def line_total(self) -> float:
        """Retourne le total pour cette ligne."""
        return self.product.price * self.quantity


class Inventory:
    """Gère la liste des produits."""

    def __init__(self):
        self.products: List[Product] = []
        self.next_id = 1

    def load_from_list(self, data: List[dict]) -> None:
        """Reconstruit les produits à partir d'une liste de dictionnaires."""
        self.products = []
        for d in data:
            p = Product(
                pid=d["id"],
                name=d["name"],
                price=d["price"],
                quantity=d["quantity"],
                image_path=d.get("image_path"),
            )
            self.products.append(p)
            if p.id >= self.next_id:
                self.next_id = p.id + 1

    def to_list(self) -> List[dict]:
        """Convertit les produits en liste de dictionnaires pour JSON."""
        result = []
        for p in self.products:
            result.append(
                {
                    "id": p.id,
                    "name": p.name,
                    "price": p.price,
                    "quantity": p.quantity,
                    "image_path": p.image_path,
                }
            )
        return result

    def add_product(self, name: str, price: float, quantity: int, image_path: Optional[str]) -> None:
        """Ajoute un produit simple."""
        p = Product(self.next_id, name, price, quantity, image_path)
        self.products.append(p)
        self.next_id += 1

    def get_product_by_id(self, pid: int) -> Optional[Product]:
        """Retourne un produit par son id, ou None."""
        for p in self.products:
            if p.id == pid:
                return p
        return None


class Cart:
    """Gère le panier de vente."""

    def __init__(self):
        self.items: List[CartItem] = []

    def add_product(self, product: Product) -> None:
        """Ajoute un produit (1 unité) au panier."""
        for item in self.items:
            if item.product.id == product.id:
                item.quantity += 1
                return
        self.items.append(CartItem(product, 1))

    def clear(self) -> None:
        """Vide le panier."""
        self.items = []

    def total(self) -> float:
        """Retourne le total du panier."""
        s = 0.0
        for item in self.items:
            s += item.line_total()
        return s


class Sale:
    """Représente une vente simple."""

    def __init__(self, items: List[CartItem], total: float, paid: float, change: float):
        self.items = items
        self.total = total
        self.paid = paid
        self.change = change
        self.timestamp = datetime.datetime.now().isoformat(timespec="seconds")

    def to_dict(self) -> dict:
        """Convertit la vente en dict pour JSON."""
        items_list = []
        for item in self.items:
            items_list.append(
                {
                    "product_id": item.product.id,
                    "name": item.product.name,
                    "unit_price": item.product.price,
                    "quantity": item.quantity,
                    "line_total": item.line_total(),
                }
            )
        return {
            "timestamp": self.timestamp,
            "total": self.total,
            "paid": self.paid,
            "change": self.change,
            "items": items_list,
        }
