import math
from abc import ABC, abstractmethod


class EnergySource(ABC):
    @abstractmethod
    def generate(self, hours) -> float: pass

    @abstractmethod
    def efficiency(self) -> float: pass

    def annual_output(self):
        return self.generate(8760)

    def describe(self):
        n = self.__class__.__name__
        return (f'{n:14s} | КПД={self.efficiency():5.1f}% | '
                f'за год={self.annual_output() / 1000:12,.1f} МВт·ч')


class SolarPanel(EnergySource):
    def __init__(self, area, efficiency_pct, peak_kw, region):
        self.area = area                      # площадь, кв.м
        self.efficiency_pct = efficiency_pct  # КПД, %
        self.peak_kw = peak_kw                # пиковая мощность, кВт
        self.region = region                  # экватор/средние широты/север

    def generate(self, hours):
        koef = {'экватор': 0.25, 'средние широты': 0.18, 'север': 0.12}
        return self.peak_kw * hours * koef[self.region]

    def efficiency(self):
        return self.efficiency_pct


class WindTurbine(EnergySource):
    def __init__(self, wind_speed, rotor_diameter, tower_height):
        self.wind_speed = wind_speed          # скорость ветра, м/с
        self.rotor_diameter = rotor_diameter  # диаметр ротора, м
        self.tower_height = tower_height      # высота башни, м

    def generate(self, hours):
        swept_area = math.pi * (self.rotor_diameter / 2) ** 2
        v = self.wind_speed * (self.tower_height / 10) ** 0.14
        power_kw = 0.5 * 1.225 * swept_area * v ** 3 * 0.4 / 1000
        return power_kw * hours * 0.35  # 0.35 — коэффициент использования

    def efficiency(self):
        return 40.0


class HydroPower(EnergySource):
    def __init__(self, head, flow, efficiency_pct):
        self.head = head                      # напор воды, м
        self.flow = flow                      # расход, куб.м/с
        self.efficiency_pct = efficiency_pct  # КПД, %

    def generate(self, hours):
        power_kw = 9.81 * self.flow * self.head * self.efficiency_pct / 100
        return power_kw * hours

    def efficiency(self):
        return self.efficiency_pct


class NuclearReactor(EnergySource):
    def __init__(self, power_mw, efficiency_pct, load_factor):
        self.power_mw = power_mw              # мощность, МВт
        self.efficiency_pct = efficiency_pct  # КПД, %
        self.load_factor = load_factor        # коэффициент загрузки

    def generate(self, hours):
        return self.power_mw * 1000 * self.load_factor * hours

    def efficiency(self):
        return self.efficiency_pct


# Полиморфный обход
sources = [
    SolarPanel(500, 20, 100, 'экватор'),
    WindTurbine(8, 80, 100),
    HydroPower(50, 20, 90),
    NuclearReactor(1000, 33, 0.9),
]

print('─' * 70)
for s in sources:
    print(s.describe())
print('─' * 70)

hours = 24
for s in sources:
    print(f'{s.__class__.__name__:14s} | выработка за {hours} ч: '
          f'{s.generate(hours):14,.1f} кВт·ч')
print('─' * 70)

total = sum(s.annual_output() for s in sources)
max_s = max(sources, key=lambda s: s.annual_output())
sorted_s = sorted(sources, key=lambda s: s.annual_output())

print(f'Суммарная выработка за год: {total / 1000:,.1f} МВт·ч')
print(f'Наибольшая выработка: {max_s.describe()}')
print('Отсортировано по годовой выработке:')
for s in sorted_s:
    print(' ', s.describe())