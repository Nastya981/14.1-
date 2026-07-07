# E-commerce ядро

## Классы Product и Category

### Product
- name: название
- description: описание
- price: цена
- quantity: количество

### Category
- name: название категории
- description: описание
- products: список товаров
- category_count: количество категорий
- product_count: количество товаров

## Запуск
```bash
python main.py
pytest tests/ -v
