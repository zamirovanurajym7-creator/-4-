from abc import ABC, abstractmethod


class Insurance(ABC):
    @abstractmethod
    def monthly_premium(self) -> float: pass

    @abstractmethod
    def description(self) -> str: pass

    def annual_premium(self):
        return self.monthly_premium() * 12

    def describe(self):
        n = self.__class__.__name__
        return (f'{n:18s} | месяц={self.monthly_premium():9.2f} сом | '
                f'год={self.annual_premium():10.2f} сом')


class CarInsurance(Insurance):
    def __init__(self, car_value, experience, vehicle_type, accidents):
        self.car_value = car_value
        self.experience = experience
        self.vehicle_type = vehicle_type
        self.accidents = accidents

    def monthly_premium(self):
        premium = self.car_value * 0.04 / 12
        if self.experience < 3:
            premium *= 1.5
        elif self.experience >= 10:
            premium *= 0.8
        premium *= 1 + 0.2 * self.accidents
        if self.vehicle_type == 'легковой':
            return premium * 1.0
        elif self.vehicle_type == 'грузовой':
            return premium * 1.3
        else:
            return premium * 1.5

    def description(self):
        return (f'Авто ({self.vehicle_type}), стоимость {self.car_value} сом, '
                f'стаж {self.experience} лет, аварий: {self.accidents}')


class HealthInsurance(Insurance):
    def __init__(self, age, chronic, region, program):
        self.age = age
        self.chronic = chronic
        self.region = region
        self.program = program

    def monthly_premium(self):
        if self.program == 'базовая':
            premium = 1500
        else:
            premium = 3000
        if self.age > 50:
            premium *= 1.5
        elif self.age > 35:
            premium *= 1.2
        if self.chronic:
            premium *= 1.4
        if self.region == 'Бишкек':
            return premium * 1.0
        elif self.region == 'Ош':
            return premium * 0.9
        else:
            return premium * 0.85

    def description(self):
        chronic = 'есть' if self.chronic else 'нет'
        return (f'Здоровье ({self.program}), возраст {self.age}, '
                f'хронические болезни: {chronic}, регион: {self.region}')


class TravelInsurance(Insurance):
    def __init__(self, days, country, trip_type, sport):
        self.days = days
        self.country = country
        self.trip_type = trip_type
        self.sport = sport

    def monthly_premium(self):
        if self.country == 'Турция':
            daily = 150 * 1.0
        elif self.country == 'Германия':
            daily = 150 * 1.5
        else:
            daily = 150 * 3.0
        if self.trip_type == 'бизнес':
            daily *= 1.3
        if self.sport:
            daily *= 1.5
        return daily * 30

    def description(self):
        sport = 'да' if self.sport else 'нет'
        return (f'Путешествие ({self.trip_type}), {self.days} дней, '
                f'страна: {self.country}, спорт: {sport}')


class PropertyInsurance(Insurance):
    def __init__(self, property_type, value, area, floor):
        self.property_type = property_type
        self.value = value
        self.area = area
        self.floor = floor

    def monthly_premium(self):
        premium = self.value * 0.005 / 12
        if self.property_type == 'дом':
            premium *= 1.3
        if self.floor == 1:
            premium *= 1.1
        return premium

    def description(self):
        return (f'Имущество ({self.property_type}), {self.area} кв.м, '
                f'этаж {self.floor}, стоимость {self.value} сом')


# Полиморфный обход
portfolio = [
    CarInsurance(800000, 5, 'легковой', 1),
    HealthInsurance(40, True, 'Бишкек', 'расширенная'),
    TravelInsurance(14, 'Турция', 'турист', True),
    PropertyInsurance('квартира', 4500000, 65, 3),
]

print('─' * 70)
for ins in portfolio:
    print(ins.describe())
    print(' ', ins.description())
    print()
print('─' * 70)

total_month = sum(i.monthly_premium() for i in portfolio)
total_year = sum(i.annual_premium() for i in portfolio)
max_i = max(portfolio, key=lambda i: i.annual_premium())
sorted_i = sorted(portfolio, key=lambda i: i.annual_premium())

print(f'Страховой портфель за месяц: {total_month:.2f} сом')
print(f'Страховой портфель за год: {total_year:.2f} сом')
print(f'Самый дорогой полис: {max_i.describe()}')
print('Отсортировано по годовой премии:')
for i in sorted_i:
    print(' ', i.describe())