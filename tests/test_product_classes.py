import pytest
from src.product_classes import Product, Category, Smartphone, LawnGrass


class TestSmartphone:
    def test_smartphone_creation(self):
        phone = Smartphone("iPhone 15", "Смартфон", 99999.0, 10,
                          "A16 Bionic", "iPhone 15 Pro", 256, "Титан")
        assert phone.name == "iPhone 15"
        assert phone.efficiency == "A16 Bionic"
        assert phone.model == "iPhone 15 Pro"
        assert phone.memory == 256
        assert phone.color == "Титан"

    def test_smartphone_is_product(self):
        phone = Smartphone("iPhone 15", "Смартфон", 99999.0, 10,
                          "A16 Bionic", "iPhone 15 Pro", 256, "Титан")
        assert isinstance(phone, Product)


class TestLawnGrass:
    def test_lawn_grass_creation(self):
        grass = LawnGrass("Газонная трава", "Для газона", 500.0, 100,
                         "Россия", 7, "Зелёный")
        assert grass.name == "Газонная трава"
        assert grass.country == "Россия"
        assert grass.germination_period == 7
        assert grass.color == "Зелёный"

    def test_lawn_grass_is_product(self):
        grass = LawnGrass("Газонная трава", "Для газона", 500.0, 100,
                         "Россия", 7, "Зелёный")
        assert isinstance(grass, Product)


class TestProductAdd:
    def test_add_same_class(self):
        p1 = Product("Товар1", "Описание", 100.0, 10)
        p2 = Product("Товар2", "Описание", 200.0, 5)
        assert p1 + p2 == 100 * 10 + 200 * 5

    def test_add_different_classes_raises_error(self):
        phone = Smartphone("iPhone", "Смартфон", 100.0, 2,
                          "A16", "Pro", 256, "Титан")
        grass = LawnGrass("Трава", "Для газона", 50.0, 10,
                         "Россия", 7, "Зелёный")
        with pytest.raises(TypeError, match="Нельзя складывать товары разных классов"):
            phone + grass


class TestCategoryAddProduct:
    def test_add_product_to_category(self):
        category = Category("Электроника", "Товары")
        product = Product("Телефон", "Смартфон", 50000.0, 10)
        category.add_product(product)
        assert len(category._Category__products) == 1

    def test_add_smartphone_to_category(self):
        category = Category("Электроника", "Товары")
        phone = Smartphone("iPhone", "Смартфон", 100.0, 2,
                          "A16", "Pro", 256, "Титан")
        category.add_product(phone)
        assert len(category._Category__products) == 1

    def test_add_invalid_object_raises_error(self):
        category = Category("Электроника", "Товары")
        with pytest.raises(TypeError, match="Можно добавлять только объекты Product"):
            category.add_product("not a product")
