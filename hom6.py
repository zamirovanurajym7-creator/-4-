from abc import ABC, abstractmethod


class GameCharacter(ABC):
    @abstractmethod
    def attack(self) -> int: pass

    @abstractmethod
    def defend(self) -> int: pass

    @abstractmethod
    def level_up(self) -> str: pass

    def describe(self):
        n = self.__class__.__name__
        return f'{n:8s} | HP={self.hp:4d}'


class Warrior(GameCharacter):
    def __init__(self, strength, armor, weapon, hp):
        self.strength = strength  # сила
        self.armor = armor        # броня
        self.weapon = weapon      # тип оружия
        self.hp = hp              # здоровье

    def attack(self):
        bonus = {'меч': 5, 'топор': 8, 'копьё': 6}
        return self.strength * 2 + bonus[self.weapon]

    def defend(self):
        return self.armor

    def level_up(self):
        self.strength += 3
        self.armor += 1
        self.hp += 10
        return f'Воин повысил уровень: сила {self.strength}, броня {self.armor}'


class Mage(GameCharacter):
    def __init__(self, magic, mana, school, hp):
        self.magic = magic    # магия
        self.mana = mana      # мана
        self.school = school  # огонь/лёд/молния
        self.hp = hp          # здоровье

    def attack(self):
        if self.mana >= 10:
            self.mana -= 10
            bonus = {'огонь': 10, 'лёд': 6, 'молния': 8}
            return self.magic * 2 + bonus[self.school]
        return self.magic // 2  # мана закончилась — слабая атака

    def defend(self):
        return self.magic // 4

    def level_up(self):
        self.magic += 4
        self.mana += 20
        self.hp += 5
        return f'Маг повысил уровень: магия {self.magic}, мана {self.mana}'


class Archer(GameCharacter):
    def __init__(self, accuracy, arrows, bow, hp):
        self.accuracy = accuracy  # меткость
        self.arrows = arrows      # запас стрел
        self.bow = bow            # короткий/длинный/арбалет
        self.hp = hp              # здоровье

    def attack(self):
        if self.arrows > 0:
            self.arrows -= 1
            bonus = {'короткий': 5, 'длинный': 10, 'арбалет': 15}
            return int(self.accuracy * 0.5) + bonus[self.bow]
        return 3  # стрелы закончились — удар в ближнем бою

    def defend(self):
        return 2

    def level_up(self):
        self.accuracy += 2
        self.arrows += 10
        self.hp += 8
        return (f'Лучник повысил уровень: меткость {self.accuracy}, '
                f'стрел {self.arrows}')


class Healer(GameCharacter):
    def __init__(self, healing, mana, defense, hp):
        self.healing = healing  # исцеление
        self.mana = mana        # мана
        self.defense = defense  # защита
        self.hp = hp            # здоровье

    def attack(self):
        return self.healing // 2 + 2

    def defend(self):
        return self.defense

    def level_up(self):
        self.healing += 3
        self.mana += 15
        self.hp += 12
        return (f'Целитель повысил уровень: исцеление {self.healing}, '
                f'мана {self.mana}')


def alive_count(fighters):
    """Количество живых персонажей."""
    return sum(1 for f in fighters if f.hp > 0)


def next_alive(fighters, i):
    """Ближайший живой персонаж после позиции i."""
    j = (i + 1) % len(fighters)
    while fighters[j].hp <= 0:
        j = (j + 1) % len(fighters)
    return fighters[j]


# Турнир: каждый персонаж атакует следующего
fighters = [
    Warrior(15, 8, 'меч', 120),
    Mage(18, 50, 'огонь', 80),
    Archer(70, 10, 'длинный', 90),
    Healer(20, 60, 6, 100),
]

print('─' * 60)
print('Участники турнира:')
for f in fighters:
    print(' ', f.describe())
print('─' * 60)

round_no = 0
while alive_count(fighters) > 1:
    round_no += 1
    print(f'Раунд {round_no}')
    for i, attacker in enumerate(fighters):
        if attacker.hp <= 0 or alive_count(fighters) == 1:
            continue
        defender = next_alive(fighters, i)
        damage = attacker.attack()
        real = max(1, damage - defender.defend())
        defender.hp -= real
        print(f'  {attacker.__class__.__name__:8s} → '
              f'{defender.__class__.__name__:8s} | урон: {real:3d} | '
              f'HP цели: {max(defender.hp, 0)}')
        if defender.hp <= 0:
            print(f'  {defender.__class__.__name__} выбывает из турнира')
    print()

winner = next(f for f in fighters if f.hp > 0)
print('─' * 60)
print(f'Победитель: {winner.describe()}')
print(winner.level_up())