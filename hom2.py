from abc import ABC, abstractmethod


class MedicalWorker(ABC):
    @abstractmethod
    def treat(self, patient) -> str: pass

    @abstractmethod
    def prescribe(self) -> str: pass

    @abstractmethod
    def calculate_workload(self) -> float: pass

    def describe(self):
        n = self.__class__.__name__
        return f'{n:12s} | нагрузка={self.calculate_workload():6.2f} ч/день'


class Therapist(MedicalWorker):
    def __init__(self, specialization, appointments_per_day, experience):
        self.specialization = specialization            # специализация
        self.appointments_per_day = appointments_per_day  # приёмов в день
        self.experience = experience                    # стаж, лет

    def treat(self, patient):
        return (f'Терапевт ({self.specialization}) провёл приём '
                f'пациента: {patient}')

    def prescribe(self):
        return 'Назначено: общее обследование и лекарства по симптомам'

    def calculate_workload(self):
        return self.appointments_per_day * 0.4


class Surgeon(MedicalWorker):
    def __init__(self, specialization, operations_per_month, category):
        self.specialization = specialization            # специализация
        self.operations_per_month = operations_per_month  # операций в месяц
        self.category = category                        # первая/высшая

    def treat(self, patient):
        return (f'Хирург ({self.specialization}, {self.category} категория) '
                f'провёл операцию пациенту: {patient}')

    def prescribe(self):
        return 'Назначено: послеоперационный режим и антибиотики'

    def calculate_workload(self):
        return self.operations_per_month * 3 / 22


class Nurse(MedicalWorker):
    def __init__(self, department, shift, patients_count):
        self.department = department          # отделение
        self.shift = shift                    # дневная/ночная/суточная
        self.patients_count = patients_count  # количество пациентов

    def treat(self, patient):
        return (f'Медсестра ({self.department}) сделала процедуры '
                f'пациенту: {patient}')

    def prescribe(self):
        return 'Выполняет назначения врача: уколы, капельницы, перевязки'

    def calculate_workload(self):
        koef = {'дневная': 1.0, 'ночная': 1.2, 'суточная': 1.5}
        return self.patients_count * 0.5 * koef[self.shift]


class Pharmacist(MedicalWorker):
    def __init__(self, pharmacy, shift, controlled_drugs):
        self.pharmacy = pharmacy                    # аптека
        self.shift = shift                          # смена
        self.controlled_drugs = controlled_drugs    # контролируемые препараты

    def treat(self, patient):
        return (f'Фармацевт ({self.pharmacy}) выдал лекарства '
                f'пациенту: {patient}')

    def prescribe(self):
        return (f'Отпуск по рецепту, контролируемых препаратов: '
                f'{len(self.controlled_drugs)}')

    def calculate_workload(self):
        return 6 + len(self.controlled_drugs) * 0.5


# Полиморфный обход
staff = [
    Therapist('семейная медицина', 20, 8),
    Surgeon('кардиохирургия', 15, 'высшая'),
    Nurse('хирургическое отделение', 'ночная', 12),
    Pharmacist('Аптека №1', 'дневная', ['морфин', 'кодеин']),
]

print('─' * 60)
for w in staff:
    print(w.describe())
    print(' ', w.treat('Иванов А.'))
    print(' ', w.prescribe())
    print()
print('─' * 60)

total = sum(w.calculate_workload() for w in staff)
avg = total / len(staff)
max_w = max(staff, key=lambda w: w.calculate_workload())
sorted_st = sorted(staff, key=lambda w: w.calculate_workload())

print('Сводка по отделению:')
print(f'Сотрудников: {len(staff)}')
print(f'Суммарная нагрузка: {total:.2f} ч/день')
print(f'Средняя нагрузка: {avg:.2f} ч/день')
print(f'Наибольшая нагрузка: {max_w.describe()}')
print('Отсортировано по нагрузке:')
for w in sorted_st:
    print(' ', w.describe())