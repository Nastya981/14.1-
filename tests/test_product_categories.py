import pytest
from src.product_categories import Product, Category


class TestProduct:
    def test_product_initialization(self):
        p = Product("Телефон", "Смартфон", 50000.0, 10)
        assert p.name == "Телефон"
        assert p.description == "Смартфон"
        assert p.price == 50000.0
        assert p.quantity == 10


class TestCategory:
    def test_category_without_products(self):
        c = Category("Электроника", "Электронные товары")
        assert c.name == "Электроника"
        assert c.description == "Электронные товары"
        assert c.products == []

    def test_category_with_products(self):
        p1 = Product("Телефон", "Смартфон", 50000.0, 10)
        p2 = Product("Ноутбук", "Игровой", 80000.0, 5)
        c = Category("Электроника", "Электронные товары", [p1, p2])
        assert len(c.products) == 2
        assert c.products[0].name == "Телефон"

    def test_category_count(self):
        count_before = Category.category_count
        Category("Кат1", "Описание1")
        Category("Кат2", "Описание2")
        assert Category.category_count == count_before + 2

    def test_product_count(self):
        count_before = Category.product_count
        p1 = Product("Товар1", "Описание1", 100.0, 10)
        p2 = Product("Товар2", "Описание2", 200.0, 5)
        Category("Категория", "Описание", [p1, p2])
        assert Category.product_count == count_before + 2
