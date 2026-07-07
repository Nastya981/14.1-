from src.product_classes import Product, Category, Smartphone, LawnGrass


def main() -> None:
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ НАСЛЕДОВАНИЯ Product -> Smartphone, LawnGrass")
    print("=" * 50)

    product = Product("Ноутбук", "Игровой ноутбук", 89999.99, 8)
    phone = Smartphone("iPhone 15", "Смартфон", 99999.0, 10,
                      "A16 Bionic", "iPhone 15 Pro", 256, "Титан")
    grass = LawnGrass("Газонная трава", "Для газона", 500.0, 100,
                     "Россия", 7, "Зелёный")

    print("\n📦 Товары:")
    print(f"  - {product}")
    print(f"  - {phone}")
    print(f"  - {grass}")

    print("\n📱 Смартфон:")
    print(f"  - Модель: {phone.model}")
    print(f"  - Процессор: {phone.efficiency}")
    print(f"  - Память: {phone.memory} ГБ")
    print(f"  - Цвет: {phone.color}")

    print("\n🌿 Газонная трава:")
    print(f"  - Страна: {grass.country}")
    print(f"  - Срок прорастания: {grass.germination_period} дней")

    phone2 = Smartphone("iPhone 14", "Смартфон", 79999.0, 5,
                       "A15 Bionic", "iPhone 14 Pro", 128, "Космический")
    total_cost = phone + phone2
    print(f"\n💰 Общая стоимость двух смартфонов: {total_cost} руб.")

    try:
        phone + grass
    except TypeError as e:
        print(f"\n❌ Ошибка: {e}")

    electronics = Category("Электроника", "Электронные товары")
    electronics.add_product(phone)
    electronics.add_product(phone2)

    print("\n📂 Категория 'Электроника':")
    print(electronics.products)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
