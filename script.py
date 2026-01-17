class Product:
    def __init__(self, name, price, stock=True):
        self.name = name
        self.price = price
        self.stock = stock  # Наявність товару

class Cart:
    def __init__(self, owner_name):
        self.owner_name = owner_name
        self.items = []  # Список для зберігання об'єктів класу Product

    def add_product(self, product):
        """Додає товар у кошик, якщо він є в наявності"""
        if product.stock:
            self.items.append(product)
            print(f"Товар '{product.name}' додано до кошика {self.owner_name}.")
        else:
            print(f"На жаль, '{product.name}' немає в наявності.")

    def remove_product(self, product_name):
        """Видаляє товар з кошика за назвою"""
        for item in self.items:
            if item.name == product_name:
                self.items.remove(item)
                print(f"Товар '{product_name}' видалено.")
                return
        print(f"Товар '{product_name}' не знайдено в кошику.")

    def calculate_total(self):
        """Підраховує загальну вартість товарів"""
        total = sum(item.price for item in self.items)
        return total

    def show_cart(self):
        """Виводить вміст кошика"""
        if not self.items:
            print(f"Кошик {self.owner_name} порожній.")
        else:
            print(f"Вміст кошика {self.owner_name}:")
            for item in self.items:
                print(f"- {item.name}: {item.price} грн")
            print(f"Загальна вартість: {self.calculate_total()} грн")

# --- Тестування програми ---

# Створюємо товари
laptop = Product("Ноутбук", 25000)
mouse = Product("Мишка", 500)
phone = Product("Смартфон", 12000, stock=False) # Немає в наявності

# Створюємо кошик для користувача
my_cart = Cart("Олександр")

# Додаємо товари (взаємодія об'єктів)
my_cart.add_product(laptop)
my_cart.add_product(mouse)
my_cart.add_product(phone) # Має вивести повідомлення про відсутність

# Виводимо результат
my_cart.show_cart()
