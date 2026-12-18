from abc import ABC, abstractmethod


class Insurance(ABC):
    @abstractmethod
    def monthly_premium(self) -> float: pass

    @abstractmethod
    def description(self) -> str: pass

    def annual_premium(self):
        return self.monthly_premium() * 12


class CarInsurance(Insurance):
    def __init__(self, car_value, experience, vehicle_type, accidents):
        self.car_value = car_value        # стоимость авто, сом
        self.experience = experience      # стаж водителя, лет
        self.vehicle_type = vehicle_type  # тип ТС
        self.accidents = accidents        # аварии за 3 года

    def monthly_premium(self):
        premium = self.car_value * 0.04 / 12
        if self.experience < 3:
            premium *= 1.5
        elif self.experience >= 10:
            premium *= 0.8
        premium *= 1 + 0.2 * self.accidents
        koef = {'легковой': 1.0, 'грузовой': 1.3, 'мотоцикл': 1.5}
        return premium * koef[self.vehicle_type]

    def description(self):
        return (f'Авто ({self.vehicle_type}), стоимость {self.car_value} сом, '
                f'стаж {self.experience} лет, аварий: {self.accidents}')


class HealthInsurance(Insurance):
    def __init__(self, age, chronic, region, program):
        self.age = age          # возраст
        self.chronic = chronic  # наличие хронических болезней
        self.region = region    # регион
        self.program = program  # базовая/расширенная

    def monthly_premium(self):
        premium = 1500 if self.program == 'базовая' else 3000
        if self.age > 50:
            premium *= 1.5
        elif self.age > 35:
            premium *= 1.2
        if self.chronic:
            premium *= 1.4
        koef = {'Бишкек': 1.0, 'Ош': 0.9, 'Каракол': 0.85}
        return premium * koef[self.region]

    def description(self):
        chronic = 'есть' if self.chronic else 'нет'
        return (f'Здоровье ({self.program}), возраст {self.age}, '
                f'хронические болезни: {chronic}, регион: {self.region}')


class TravelInsurance(Insurance):
    def __init__(self, days, country, trip_type, sport):
        self.days = days            # дней поездки
        self.country = country      # страна
        self.trip_type = trip_type  # турист/бизнес
        self.sport = sport          # включён ли спорт

    def monthly_premium(self):
        koef = {'Турция': 1.0, 'Германия': 1.5, 'США': 3.0}
        daily = 150 * koef[self.country]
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
        self.property_type = property_type  # квартира/дом
        self.value = value                  # стоимость, сом
        self.area = area                    # площадь, кв.м
        self.floor = floor                  # этаж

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

print('─' * 80)
for ins in portfolio:
    n = ins.__class__.__name__
    print(f'{n:18s} | {ins.description()}')
    print(f'{"":18s} | в месяц: {ins.monthly_premium():9.2f} сом | '
          f'в год: {ins.annual_premium():10.2f} сом')
    print()
print('─' * 80)

total_month = sum(i.monthly_premium() for i in portfolio)
total_year = sum(i.annual_premium() for i in portfolio)
max_i = max(portfolio, key=lambda i: i.annual_premium())
sorted_i = sorted(portfolio, key=lambda i: i.annual_premium())

print(f'Страховой портфель за месяц: {total_month:.2f} сом')
print(f'Страховой портфель за год: {total_year:.2f} сом')
print(f'Самый дорогой полис: {max_i.__class__.__name__}, '
      f'{max_i.annual_premium():.2f} сом в год')
print('Отсортировано по годовой премии:')
for i in sorted_i:
    print(f'  {i.__class__.__name__:18s} | {i.annual_premium():10.2f} сом')