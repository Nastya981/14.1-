"""
Модуль с классами Product и Category для интернет-магазина
"""

from typing import List, Optional


class Product:
    """Класс для представления товара"""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    def __str__(self) -> str:
        """Строковое представление товара"""
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """
        Магический метод сложения для подсчёта общей стоимости товаров

        Args:
            other: Другой объект Product

        Returns:
            Сумма произведений цены на количество у двух товаров
        """
        if not isinstance(other, Product):
            raise TypeError("Можно складывать только объекты Product")
        return (self.__price * self.quantity) + (other.__price * other.quantity)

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
    __products: List[Product]

    def __init__(self, name: str, description: str, products: Optional[List[Product]] = None) -> None:
        self.name = name
        self.description = description
        self.__products = products if products else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def __str__(self) -> str:
        """
        Строковое представление категории
        Считает общее количество товаров на складе
        """
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    @property
    def products(self) -> str:
        """
        Геттер для списка товаров в виде строки
        Теперь использует __str__ каждого продукта
        """
        if not self.__products:
            return ""

        result = ""
        for product in self.__products:
            result += str(product) + "\n"
        return result.rstrip("\n")

    def add_product(self, product: Product) -> None:
        """
        Метод для добавления продукта в категорию
        """
        self.__products.append(product)
        Category.product_count += 1
