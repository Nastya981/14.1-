from src.product_categories import Product, Category


def main() -> None:
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССОВ Product И Category")
    print("=" * 50)

    p1 = Product("Смартфон", "Мощный смартфон", 50000.0, 15)
    p2 = Product("Ноутбук", "Игровой ноутбук", 89999.99, 8)
    p3 = Product("Наушники", "Беспроводные наушники", 5000.0, 30)

    print("\n📦 Товары:")
    print(f"  - {p1.name}: {p1.price} руб. (в наличии: {p1.quantity} шт.)")
    print(f"  - {p2.name}: {p2.price} руб. (в наличии: {p2.quantity} шт.)")
    print(f"  - {p3.name}: {p3.price} руб. (в наличии: {p3.quantity} шт.)")

    electronics = Category("Электроника", "Электронные товары", [p1, p2])
    audio = Category("Аудио", "Аудио-товары", [p3])

    print("\n📂 Категории:")
    print(f"  - {electronics.name}: товаров: {len(electronics.products)}")
    print(f"  - {audio.name}: товаров: {len(audio.products)}")

    print("\n📊 Статистика:")
    print(f"  - Всего категорий: {Category.category_count}")
    print(f"  - Всего товаров: {Category.product_count}")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
