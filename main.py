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
    print(f"  - {product1}")  # Используем __str__
    print(f"  - {product2}")
    print(f"  - {product3}")

    # Проверка магического метода сложения
    total_cost = product1 + product2
    print(f"\n💰 Общая стоимость товаров (Смартфон + Ноутбук): {total_cost} руб.")

    # Создаём категории
    electronics = Category("Электроника", "Электронные товары", [product1, product2])
    audio = Category("Аудио", "Аудио-товары")
    audio.add_product(product3)

    print("\n📂 Категории:")
    print(f"  - {electronics}")  # Используем __str__
    print(f"  - {audio}")

    print("\n📋 Товары в категории 'Электроника':")
    print(electronics.products)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
