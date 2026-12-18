import random

class Item:
    def __init__(self, name, value, chance, damage):
        self.name = name
        self.value = value
        self.chance = chance
        self.damage = damage

    def __repr__(self):
        return self.name

class Character:
    def __init__(self, name, damage, hp):
        self.name = name
        self.damage = damage
        self.hp = hp

    def attack(self, target):
        target.hp  -= self.damage
        return target.hp

    def __str__(self):
        return f"Существо: {self.name}. Урон: {self.damage}. Здоровье: {self.hp}"

class Monster(Character):
    def __init__(self, name, damage, hp, chancecrit, crit, EX, drop):
        super().__init__(name, damage, hp)
        self.chancecrit = chancecrit
        self.crit = crit
        self.EX = EX
        self.drop = drop

    def attack(self, target):
        damage = self.damage
        if random.random() < self.chancecrit:
            damage *= self.crit
        target.hp -= damage
        return target.hp

    def dropsystem(self):
        result = []
        for item in self.drop:
            if random.random() < item.chance:
                result.append(item)
        return result

    def __str__(self):
        return f"{super().__str__()}. Опыт: {self.EX}. Крит: x{self.crit}. Шанс крита: {self.chancecrit}. Предметы которые могут выпасть: {self.drop}"

class Player(Character):
    def __init__(self, name, hp, chancecrit, crit, inventory, lvl, heal, weapon=None):
        super().__init__(name, hp)
        self.chancecrit = chancecrit
        self.crit = crit
        self.inventory = inventory
        self.lvl = lvl
        self.heal = heal
        self.weapon = weapon

    def equip(self, item):
        self.weapon = item
    
    def attack(self, target):
        damage = self.weapon.damage if self.weapon else 0
        if random.random() < self.chancecrit:
            damage *= self.crit
        target.hp -= damage
        return target.hp

    def healing(self):
        self.hp += self.heal
        return self.hp

    def __str__(self):
        return f"{super().__str__()}. Крит: x{self.crit}. Шанс крита: {self.chancecrit}. Предметы в инвентаре: {self.inventory}. Уровень: {self.lvl}. Восстановление здоровья: {self.heal}"

I1 = Item("Меч", 30, 0.6)
I2 = Item("Броня", 25, 0.7)
I3 = Item("Меч Рыцаря", 150, 0.5)
I4 = Item("Доспехи Рыцаря", 200, 0.4)
I5 = Item("Супер Крутой Легендарный Драконий Меч", 1000, 0.1)
I6 = Item("Броня Дракона", 850, 0.1)

C1 = Character("Торговец", 1, 45)

M1 = Monster("Огр", 15, 100, 0.1, 2, 10, [I1, I2])
M2 = Monster("Оборотень", 20, 140, 0.3, 2, 30, [I3, I4])
M3 = Monster("Дракон", 200, 1500, 0.2, 3, 400, [I5, I6])

P1 = Player("Qwerty123", 1000, 0.4, 2, [I1, I2], 19, 300)
P2 = Player("Admin", 100000, 1.0, 100, [I1, I2, I3], 1000000, 100000000)


enemy = M1
igrok = P1

while igrok.hp > 0 and enemy.hp > 0:
    print(f"\nИгрок: {igrok.name}. Здоровья: {igrok.hp}")
    print(f"\nВаш Противник: {enemy.name}. Здоровья: {enemy.hp}HP, Урон {enemy.damage}")
    print(f"\n1. Атаковать")
    print("2. Полечиться")
    print("3. Статы")
    print("0. Выйти")

    choice = input("Выберите действие: ")

    if choice == "1":
        P1.attack(enemy)
        print(f"\nВы атаковали {enemy.name}! Осталось здоровья: {enemy.hp}HP")
        if enemy.hp > 0:
            enemy.attack(P1)
            print(f"{enemy.name} бьет в ответ! У вас осталось: {igrok.hp}HP!")
    elif choice == "2":
        P1.healing()
        print(f"\nВы полечились! Ваше здоровье: {igrok.hp}HP")
    elif choice == "3":
        print(P1)
    elif choice == "0":
        print("\nВыход из игры.")
        break
    else: 
        print("Неверный выбор, введите 0, 1, 2 или 3.")


    if enemy.hp <= 0:
        loot = enemy.dropsystem()
        igrok.inventory.extend(loot)
        print(f"\nВы выиграли! Выпало: {loot}")
    elif igrok.hp <= 0:
        print("\nВы проиграли!")