from abc import ABC, abstractmethod


class Spacecraft(ABC):
    @abstractmethod
    def launch(self) -> str: pass

    @abstractmethod
    def mission_description(self) -> str: pass

    @abstractmethod
    def fuel_consumption(self, distance_km) -> float: pass

    def describe(self):
        n = self.__class__.__name__
        return f'{n:12s} | {self.mission_description()}'


class Satellite(Spacecraft):
    def __init__(self, orbit_km, period_min, purpose):
        self.orbit_km = orbit_km          # орбита, км
        self.period_min = period_min      # период обращения, мин
        self.purpose = purpose            # связь/навигация/наблюдение/метео

    def launch(self):
        return f'Спутник запущен на орбиту {self.orbit_km} км'

    def mission_description(self):
        return (f'Назначение: {self.purpose}, орбита: {self.orbit_km} км, '
                f'период: {self.period_min} мин')

    def fuel_consumption(self, distance_km):
        return distance_km * 0.5


class SpaceStation(Spacecraft):
    def __init__(self, crew, modules, service_life, experiments):
        self.crew = crew                  # экипаж, чел
        self.modules = modules            # количество модулей
        self.service_life = service_life  # срок службы, лет
        self.experiments = experiments    # список экспериментов

    def launch(self):
        return f'Станция выведена на орбиту, модулей: {self.modules}'

    def mission_description(self):
        return (f'Экипаж: {self.crew} чел, модулей: {self.modules}, '
                f'срок службы: {self.service_life} лет, '
                f'экспериментов: {len(self.experiments)}')

    def fuel_consumption(self, distance_km):
        return distance_km * 2.0 + self.modules * 10


class Rover(Spacecraft):
    def __init__(self, planet, speed, energy_source, distance_passed):
        self.planet = planet                    # планета
        self.speed = speed                      # скорость, км/ч
        self.energy_source = energy_source      # солнечный/ядерный
        self.distance_passed = distance_passed  # пройдено, км

    def launch(self):
        return f'Ровер доставлен на планету: {self.planet}'

    def mission_description(self):
        return (f'Планета: {self.planet}, скорость: {self.speed} км/ч, '
                f'энергия: {self.energy_source}, пройдено: '
                f'{self.distance_passed} км')

    def fuel_consumption(self, distance_km):
        if self.energy_source == 'солнечный':
            return 0.0
        return distance_km * 0.01


class Probe(Spacecraft):
    def __init__(self, target, distance_mln_km, is_active):
        self.target = target                    # планета/комета/астероид
        self.distance_mln_km = distance_mln_km  # расстояние, млн км
        self.is_active = is_active              # активна ли

    def launch(self):
        return f'Зонд запущен к цели: {self.target}'

    def mission_description(self):
        status = 'активна' if self.is_active else 'неактивна'
        return (f'Цель: {self.target}, расстояние: '
                f'{self.distance_mln_km} млн км, {status}')

    def fuel_consumption(self, distance_km):
        return distance_km * 0.8


# Полиморфный обход
spacecrafts = [
    Satellite(35786, 1436, 'связь'),
    SpaceStation(6, 16, 15, ['биология', 'материаловедение', 'медицина']),
    Rover('Марс', 0.15, 'ядерный', 28),
    Probe('астероид', 300, True),
]

print('─' * 70)
for s in spacecrafts:
    print(s.launch())
    print(s.describe())
    print()
print('─' * 70)

distance = 1000
for s in spacecrafts:
    print(f'{s.__class__.__name__:12s} | расход топлива на {distance} км: '
          f'{s.fuel_consumption(distance):8.2f} кг')
print('─' * 70)

total = sum(s.fuel_consumption(distance) for s in spacecrafts)
max_f = max(spacecrafts, key=lambda s: s.fuel_consumption(distance))
sorted_sc = sorted(spacecrafts, key=lambda s: s.fuel_consumption(distance))

print(f'Суммарный расход топлива: {total:.2f} кг')
print(f'Наибольший расход: {max_f.describe()}')
print('Отсортировано по расходу топлива:')
for s in sorted_sc:
    print(' ', s.describe())