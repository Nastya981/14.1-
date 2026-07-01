"""
Тесты для классов Product и Category
"""

import pytest
from src.product_categories import Product, Category


class TestProduct:
    """Тесты для класса Product"""

    def test_product_initialization(self):
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        assert product.name == "Телефон"
        assert product.description == "Смартфон"
        assert product.price == 50000.0
        assert product.quantity == 10

    def test_product_str(self):
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        expected = "Телефон, 50000.0 руб. Остаток: 10 шт."
        assert str(product) == expected

    def test_product_add(self):
        product1 = Product("Товар1", "Описание1", 100.0, 10)
        product2 = Product("Товар2", "Описание2", 200.0, 5)
        result = product1 + product2
        assert result == 100 * 10 + 200 * 5  # 1000 + 1000 = 2000

    def test_product_add_invalid_type(self):
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        with pytest.raises(TypeError):
            product + "строка"

    def test_product_price_setter_valid(self):
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        product.price = 45000.0
        assert product.price == 45000.0

    def test_product_price_setter_invalid(self, capsys):
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        product.price = -100
        captured = capsys.readouterr()
        assert "Цена не должна быть нулевая или отрицательная" in captured.out
        assert product.price == 50000.0

    def test_product_new_product_classmethod(self):
        product_data = {
            "name": "Планшет",
            "description": "Сенсорный планшет",
            "price": 30000.0,
            "quantity": 10
        }
        product = Product.new_product(product_data)
        assert product.name == "Планшет"
        assert product.price == 30000.0
        assert product.quantity == 10


class TestCategory:
    """Тесты для класса Category"""

    def test_category_initialization_without_products(self):
        category = Category("Электроника", "Электронные товары")
        assert category.name == "Электроника"
        assert category.description == "Электронные товары"
        assert category._Category__products == []

    def test_category_initialization_with_products(self):
        product1 = Product("Телефон", "Смартфон", 50000.0, 10)
        product2 = Product("Ноутбук", "Игровой", 80000.0, 5)
        category = Category("Электроника", "Электронные товары", [product1, product2])
        assert len(category._Category__products) == 2
        assert category._Category__products[0].name == "Телефон"

    def test_category_str(self):
        product1 = Product("Телефон", "Смартфон", 50000.0, 10)
        product2 = Product("Ноутбук", "Игровой", 80000.0, 5)
        category = Category("Электроника", "Электронные товары", [product1, product2])
        expected = "Электроника, количество продуктов: 15 шт."
        assert str(category) == expected

    def test_category_add_product(self):
        category = Category("Электроника", "Электронные товары")
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        category.add_product(product)
        assert len(category._Category__products) == 1
        assert category._Category__products[0].name == "Телефон"

    def test_category_add_product_increments_count(self):
        initial_count = Category.product_count
        category = Category("Электроника", "Электронные товары")
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        category.add_product(product)
        assert Category.product_count == initial_count + 1

    def test_category_products_getter(self):
        product1 = Product("Телефон", "Смартфон", 50000.0, 10)
        product2 = Product("Ноутбук", "Игровой", 80000.0, 5)
        category = Category("Электроника", "Электронные товары", [product1, product2])
        result = category.products
        assert "Телефон, 50000.0 руб. Остаток: 10 шт." in result
        assert "Ноутбук, 80000.0 руб. Остаток: 5 шт." in result

    def test_category_count_increments(self):
        initial_count = Category.category_count
        category1 = Category("Кат1", "Описание1")
        category2 = Category("Кат2", "Описание2")
        assert Category.category_count == initial_count + 2

    def test_product_count_increments(self):
        initial_count = Category.product_count
        product1 = Product("Товар1", "Описание1", 100.0, 10)
        product2 = Product("Товар2", "Описание2", 200.0, 5)
        Category("Категория", "Описание", [product1, product2])
        assert Category.product_count == initial_count + 2
