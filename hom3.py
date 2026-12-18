from abc import ABC, abstractmethod


class Beverage(ABC):
    @abstractmethod
    def description(self) -> str: pass

    @abstractmethod
    def calories(self) -> float: pass

    @abstractmethod
    def price(self) -> float: pass

    def describe(self):
        n = self.__class__.__name__
        return (f'{n:9s} | {self.description():50s} | '
                f'{self.calories():6.1f} ккал | {self.price():7.2f} сом')


class Coffee(Beverage):
    def __init__(self, coffee_type, volume, has_milk, sugar):
        self.coffee_type = coffee_type  # тип кофе
        self.volume = volume            # объём, мл
        self.has_milk = has_milk        # наличие молока
        self.sugar = sugar              # количество ложек сахара

    def description(self):
        milk = 'да' if self.has_milk else 'нет'
        return (f'{self.coffee_type}, {self.volume} мл, молоко: {milk}, '
                f'сахар: {self.sugar}')

    def calories(self):
        milk_cal = self.volume * 0.2 if self.has_milk else 0
        return self.volume * 0.1 + milk_cal + self.sugar * 20

    def price(self):
        milk_price = 20 if self.has_milk else 0
        return 80 + self.volume * 0.2 + milk_price


class Tea(Beverage):
    def __init__(self, tea_type, volume, additives):
        self.tea_type = tea_type    # тип чая
        self.volume = volume        # объём, мл
        self.additives = additives  # список добавок

    def description(self):
        return (f'{self.tea_type} чай, {self.volume} мл, '
                f'добавки: {", ".join(self.additives)}')

    def calories(self):
        return self.volume * 0.01 + len(self.additives) * 15

    def price(self):
        return 50 + self.volume * 0.1 + len(self.additives) * 10


class Juice(Beverage):
    def __init__(self, fruit, volume, kind, concentration):
        self.fruit = fruit                  # фрукт
        self.volume = volume                # объём, мл
        self.kind = kind                    # натуральный/нектар
        self.concentration = concentration  # концентрация, %

    def description(self):
        return (f'{self.fruit}, {self.volume} мл, {self.kind}, '
                f'концентрация: {self.concentration}%')

    def calories(self):
        return self.volume * 0.45 * self.concentration / 100

    def price(self):
        natural_price = 30 if self.kind == 'натуральный' else 0
        return 70 + self.volume * 0.15 + natural_price


class Smoothie(Beverage):
    def __init__(self, ingredients, volume, smoothie_type):
        self.ingredients = ingredients      # список ингредиентов
        self.volume = volume                # объём, мл
        self.smoothie_type = smoothie_type  # фруктовый/овощной/протеиновый

    def description(self):
        return (f'{self.smoothie_type}, {self.volume} мл, '
                f'ингредиентов: {len(self.ingredients)}')

    def calories(self):
        return self.volume * 0.6 + len(self.ingredients) * 10

    def price(self):
        return 120 + self.volume * 0.1 + len(self.ingredients) * 15


# Полиморфный обход
menu = [
    Coffee('капучино', 250, True, 1),
    Tea('зелёный', 300, ['лимон', 'мёд']),
    Juice('апельсин', 200, 'натуральный', 100),
    Smoothie(['банан', 'клубника', 'йогурт'], 350, 'фруктовый'),
]

print('─' * 85)
print('МЕНЮ КАФЕ')
print('─' * 85)
for b in menu:
    print(b.describe())
print('─' * 85)

total = sum(b.price() for b in menu)
min_cal = min(menu, key=lambda b: b.calories())
sorted_m = sorted(menu, key=lambda b: b.calories())

print(f'Стоимость всех напитков: {total:.2f} сом')
print(f'Самый низкокалорийный: {min_cal.describe()}')
print('Отсортировано по калорийности:')
for b in sorted_m:
    print(' ', b.describe())