from abc import ABC, abstractmethod


class Trip(ABC):
    @abstractmethod
    def cost(self) -> float: pass

    @abstractmethod
    def duration_hours(self) -> float: pass

    @abstractmethod
    def co2_emission(self) -> float: pass

    def describe(self):
        n = self.__class__.__name__
        return (f'{n:9s} | цена={self.cost():9.2f} сом | '
                f'время={self.duration_hours():5.1f} ч | '
                f'CO2={self.co2_emission():7.2f} кг')


class TaxiTrip(Trip):
    def __init__(self, km, price_per_km, taxi_type, rush_hour):
        self.km = km                      # расстояние, км
        self.price_per_km = price_per_km  # цена за км
        self.taxi_type = taxi_type        # эконом/комфорт/бизнес
        self.rush_hour = rush_hour        # час пик: True/False

    def cost(self):
        if self.taxi_type == 'эконом':
            price = self.km * self.price_per_km * 1.0
        elif self.taxi_type == 'комфорт':
            price = self.km * self.price_per_km * 1.3
        else:
            price = self.km * self.price_per_km * 1.8
        if self.rush_hour:
            price = price * 1.25
        return price

    def duration_hours(self):
        if self.rush_hour:
            speed = 40
        else:
            speed = 60
        return self.km / speed

    def co2_emission(self):
        return self.km * 0.12


class BusTrip(Trip):
    def __init__(self, route, ticket_price, transfers, length_km):
        self.route = route                # маршрут
        self.ticket_price = ticket_price  # стоимость билета
        self.transfers = transfers        # пересадки
        self.length_km = length_km        # длина маршрута, км

    def cost(self):
        return self.ticket_price + self.transfers * 50

    def duration_hours(self):
        return self.length_km / 55 + self.transfers * 1.0

    def co2_emission(self):
        return self.length_km * 0.03


class AirTrip(Trip):
    def __init__(self, distance, travel_class, extra_baggage):
        self.distance = distance            # расстояние, км
        self.travel_class = travel_class    # эконом/бизнес/первый
        self.extra_baggage = extra_baggage  # доп. багаж, кг

    def cost(self):
        if self.travel_class == 'эконом':
            price = self.distance * 8 * 1.0
        elif self.travel_class == 'бизнес':
            price = self.distance * 8 * 2.5
        else:
            price = self.distance * 8 * 4.0
        return price + self.extra_baggage * 200

    def duration_hours(self):
        return self.distance / 800 + 3  # + время в аэропорту

    def co2_emission(self):
        return self.distance * 0.25


class TrainTrip(Trip):
    def __init__(self, distance, wagon_class, speed):
        self.distance = distance        # расстояние, км
        self.wagon_class = wagon_class  # плацкарт/купе/СВ
        self.speed = speed              # скорость, км/ч

    def cost(self):
        if self.wagon_class == 'плацкарт':
            return self.distance * 3 * 1.0
        elif self.wagon_class == 'купе':
            return self.distance * 3 * 1.5
        else:
            return self.distance * 3 * 2.5

    def duration_hours(self):
        return self.distance / self.speed

    def co2_emission(self):
        return self.distance * 0.04


# Полиморфный обход
trips = [
    TaxiTrip(700, 20, 'эконом', False),
    BusTrip('Бишкек – Ош', 1200, 1, 680),
    AirTrip(700, 'эконом', 10),
    TrainTrip(700, 'купе', 80),
]

print('─' * 75)
for t in trips:
    print(t.describe())
print('─' * 75)

total = sum(t.cost() for t in trips)
cheapest = min(trips, key=lambda t: t.cost())
fastest = min(trips, key=lambda t: t.duration_hours())
greenest = min(trips, key=lambda t: t.co2_emission())
# оптимальный: стоимость + время (1 час = 200 сом)
optimal = min(trips, key=lambda t: t.cost() + t.duration_hours() * 200)
sorted_t = sorted(trips, key=lambda t: t.cost())

print(f'Суммарная стоимость всех маршрутов: {total:.2f} сом')
print(f'Самый дешёвый: {cheapest.describe()}')
print(f'Самый быстрый: {fastest.describe()}')
print(f'Самый экологичный: {greenest.describe()}')
print(f'Оптимальный маршрут: {optimal.describe()}')
print('Отсортировано по стоимости:')
for t in sorted_t:
    print(' ', t.describe())