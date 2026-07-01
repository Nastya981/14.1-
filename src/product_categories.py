"""
Модуль с классами Product и Category для интернет-магазина
"""

from typing import List, Optional


class Product:
    """Класс для представления товара"""

    name: str
    description: str
    __price: float  # Приватный атрибут цены
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        """Геттер для цены"""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Сеттер для цены с проверкой"""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        """
        Класс-метод для создания продукта из словаря

        Args:
            product_data: Словарь с данными товара

        Returns:
            Экземпляр класса Product
        """
        return cls(
            name=product_data.get("name", ""),
            description=product_data.get("description", ""),
            price=product_data.get("price", 0.0),
            quantity=product_data.get("quantity", 0)
        )


class Category:
    """Класс для представления категории товаров"""

    category_count: int = 0
    product_count: int = 0

    name: str
    description: str
    __products: List[Product]  # Приватный атрибут

    def __init__(self, name: str, description: str, products: Optional[List[Product]] = None) -> None:
        self.name = name
        self.description = description
        self.__products = products if products else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    @property
    def products(self) -> str:
        """
        Геттер для списка товаров в виде строки

        Returns:
            Строка с товарами в формате "Название продукта, X руб. Остаток: X шт.\n"
        """
        if not self.__products:
            return ""

        result = ""
        for product in self.__products:
            result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return result.rstrip("\n")

    def add_product(self, product: Product) -> None:
        """
        Метод для добавления продукта в категорию

        Args:
            product: Объект класса Product
        """
        self.__products.append(product)
        Category.product_count += 1
