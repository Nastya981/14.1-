"""
Главный модуль для демонстрации работы классов Product и Category
"""

from src.product_categories import Product, Category


def main() -> None:
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССОВ Product И Category")
    print("=" * 50)

    # Создаём товары
    product1 = Product("Смартфон", "Мощный смартфон", 50000.0, 15)
    product2 = Product("Ноутбук", "Игровой ноутбук", 89999.99, 8)
    product3 = Product("Наушники", "Беспроводные наушники", 5000.0, 30)

    print("\n📦 Товары:")
    print(f"  - {product1.name}: {product1.price} руб. (в наличии: {product1.quantity} шт.)")
    print(f"  - {product2.name}: {product2.price} руб. (в наличии: {product2.quantity} шт.)")
    print(f"  - {product3.name}: {product3.price} руб. (в наличии: {product3.quantity} шт.)")

    # Создаём категории
    electronics = Category("Электроника", "Электронные товары", [product1, product2])
    audio = Category("Аудио", "Аудио-товары")

    # Добавляем товар через метод add_product
    audio.add_product(product3)

    print("\n📂 Категории:")
    print(f"  - {electronics.name}: товаров: {len(electronics._Category__products)}")
    print(f"  - {audio.name}: товаров: {len(audio._Category__products)}")

    # Проверка геттера
    print("\n📋 Товары в категории 'Электроника':")
    print(electronics.products)

    print("\n📊 Статистика:")
    print(f"  - Всего категорий: {Category.category_count}")
    print(f"  - Всего товаров: {Category.product_count}")

    # Проверка сеттера
    print("\n💰 Изменение цены:")
    print(f"Текущая цена смартфона: {product1.price} руб.")
    product1.price = 45000.0
    print(f"Новая цена смартфона: {product1.price} руб.")

    # Попытка установить отрицательную цену
    product1.price = -100
    print(f"Цена после попытки установки отрицательной: {product1.price} руб.")

    # Класс-метод new_product
    print("\n🆕 Создание товара через класс-метод:")
    product_data = {
        "name": "Планшет",
        "description": "Сенсорный планшет",
        "price": 30000.0,
        "quantity": 10
    }
    tablet = Product.new_product(product_data)
    print(f"  - {tablet.name}: {tablet.price} руб. (в наличии: {tablet.quantity} шт.)")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
