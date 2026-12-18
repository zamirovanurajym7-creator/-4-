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
        self.strength = strength
        self.armor = armor
        self.weapon = weapon
        self.hp = hp

    def attack(self):
        if self.weapon == 'меч':
            return self.strength * 2 + 5
        elif self.weapon == 'топор':
            return self.strength * 2 + 8
        else:
            return self.strength * 2 + 6

    def defend(self):
        return self.armor

    def level_up(self):
        self.strength += 3
        self.armor += 1
        self.hp += 10
        return f'Воин повысил уровень: сила {self.strength}, броня {self.armor}'


class Mage(GameCharacter):
    def __init__(self, magic, mana, school, hp):
        self.magic = magic
        self.mana = mana
        self.school = school
        self.hp = hp

    def attack(self):
        if self.mana >= 10:
            self.mana -= 10
            if self.school == 'огонь':
                return self.magic * 2 + 10
            elif self.school == 'лёд':
                return self.magic * 2 + 6
            else:
                return self.magic * 2 + 8
        return self.magic // 2

    def defend(self):
        return self.magic // 4

    def level_up(self):
        self.magic += 4
        self.mana += 20
        self.hp += 5
        return f'Маг повысил уровень: магия {self.magic}, мана {self.mana}'


class Archer(GameCharacter):
    def __init__(self, accuracy, arrows, bow, hp):
        self.accuracy = accuracy
        self.arrows = arrows
        self.bow = bow
        self.hp = hp

    def attack(self):
        if self.arrows > 0:
            self.arrows -= 1
            if self.bow == 'короткий':
                return int(self.accuracy * 0.5) + 5
            elif self.bow == 'длинный':
                return int(self.accuracy * 0.5) + 10
            else:
                return int(self.accuracy * 0.5) + 15
        return 3

    def defend(self):
        return 2

    def level_up(self):
        self.accuracy += 2
        self.arrows += 10
        self.hp += 8
        return f'Лучник повысил уровень: меткость {self.accuracy}, стрел {self.arrows}'


class Healer(GameCharacter):
    def __init__(self, healing, mana, defense, hp):
        self.healing = healing
        self.mana = mana
        self.defense = defense
        self.hp = hp

    def attack(self):
        return self.healing // 2 + 2

    def defend(self):
        return self.defense

    def level_up(self):
        self.healing += 3
        self.mana += 15
        self.hp += 12
        return f'Целитель повысил уровень: исцеление {self.healing}, мана {self.mana}'


# Полиморфный обход и турнир
fighters = [
    Warrior(15, 8, 'меч', 120),
    Mage(18, 50, 'огонь', 80),
    Archer(70, 10, 'длинный', 90),
    Healer(20, 60, 6, 100),
]

print('─' * 50)
print('Участники турнира:')
for f in fighters:
    print(f.describe())
print('─' * 50)

# Каждый персонаж атакует следующего
for i in range(len(fighters)):
    attacker = fighters[i]
    if i + 1 < len(fighters):
        defender = fighters[i + 1]
    else:
        defender = fighters[0]

    damage = attacker.attack() - defender.defend()
    if damage < 0:
        damage = 0
    defender.hp -= damage
    print(f'{attacker.__class__.__name__:8s} -> '
          f'{defender.__class__.__name__:8s} | урон: {damage:2d} | HP цели: {defender.hp}')

print('─' * 50)

winner = max(fighters, key=lambda f: f.hp)
sorted_f = sorted(fighters, key=lambda f: f.hp)

print(f'Победитель: {winner.describe()}')
print(winner.level_up())
print('Отсортировано по HP:')
for f in sorted_f:
    print(' ', f.describe())