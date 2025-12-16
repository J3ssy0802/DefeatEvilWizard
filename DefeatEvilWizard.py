# Base Character class
import random

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        # Random damage between 80% and 120% of attack power
        min_damage = int(self.attack_power * 0.8)
        max_damage = int(self.attack_power * 1.2)
        damage = random.randint(min_damage, max_damage)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self, amount=20):
        old_health = self.health
        self.health = min(self.health + amount, self.max_health)
        actual_heal = self.health - old_health
        print(f"{self.name} heals for {actual_heal} HP! Current health: {self.health}/{self.max_health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
        self.shield_bash_cooldown = 0
        self.berserker_active = False

    def shield_bash(self, opponent):
        if self.shield_bash_cooldown > 0:
            print(f"Shield Bash is on cooldown for {self.shield_bash_cooldown} more turns!")
            return False
        damage = 35
        opponent.health -= damage
        print(f"{self.name} uses Shield Bash on {opponent.name} for {damage} damage and stuns them!")
        self.shield_bash_cooldown = 3
        return True

    def berserker_rage(self):
        if self.berserker_active:
            print("Berserker Rage is already active!")
            return False
        self.attack_power += 15
        self.berserker_active = True
        print(f"{self.name} enters Berserker Rage! Attack power increased by 15!")
        return True

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
        self.mana = 100
        self.mana_shield_active = False

    def fireball(self, opponent):
        mana_cost = 30
        if self.mana < mana_cost:
            print(f"Not enough mana! Need {mana_cost}, have {self.mana}")
            return False
        damage = 50
        opponent.health -= damage
        self.mana -= mana_cost
        print(f"{self.name} casts Fireball on {opponent.name} for {damage} damage! Mana: {self.mana}/100")
        return True

    def mana_shield(self):
        mana_cost = 40
        if self.mana < mana_cost:
            print(f"Not enough mana! Need {mana_cost}, have {self.mana}")
            return False
        if self.mana_shield_active:
            print("Mana Shield is already active!")
            return False
        self.mana -= mana_cost
        self.mana_shield_active = True
        print(f"{self.name} activates Mana Shield! Next attack will be reduced by 50%. Mana: {self.mana}/100")
        return True

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)
        self.dark_energy = 50

    def regenerate(self):
        self.health += 5
        self.dark_energy = min(self.dark_energy + 10, 100)
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

    def dark_bolt(self, opponent):
        if self.dark_energy < 25:
            print(f"{self.name} doesn't have enough dark energy!")
            return False
        damage = 40
        opponent.health -= damage
        self.dark_energy -= 25
        print(f"{self.name} hurls a Dark Bolt at {opponent.name} for {damage} damage!")
        return True

    def life_drain(self, opponent):
        if self.dark_energy < 35:
            print(f"{self.name} doesn't have enough dark energy!")
            return False
        damage = 25
        opponent.health -= damage
        self.health = min(self.health + damage, self.max_health)
        self.dark_energy -= 35
        print(f"{self.name} drains {damage} life from {opponent.name}!")
        print(f"{self.name}'s health: {self.health}/{self.max_health}")
        return True

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)
        self.poison_arrow_cooldown = 0

    def poison_arrow(self, opponent):
        if self.poison_arrow_cooldown > 0:
            print(f"Poison Arrow is on cooldown for {self.poison_arrow_cooldown} more turns!")
            return False
        damage = 25
        poison_damage = 10
        opponent.health -= damage
        print(f"{self.name} shoots a Poison Arrow at {opponent.name} for {damage} damage!")
        print(f"{opponent.name} is poisoned and will take {poison_damage} damage per turn for 3 turns!")
        self.poison_arrow_cooldown = 4
        return True

    def multi_shot(self, opponent):
        shots = 3
        damage_per_shot = 12
        total_damage = shots * damage_per_shot
        opponent.health -= total_damage
        print(f"{self.name} fires {shots} arrows at {opponent.name} for {damage_per_shot} damage each!")
        print(f"Total damage: {total_damage}")
        return True

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=20)
        self.holy_power = 0
        self.divine_protection_cooldown = 0

    def holy_strike(self, opponent):
        damage = 30
        heal = 15
        opponent.health -= damage
        self.health = min(self.health + heal, self.max_health)
        self.holy_power += 1
        print(f"{self.name} uses Holy Strike on {opponent.name} for {damage} damage and heals for {heal} HP!")
        print(f"Holy Power: {self.holy_power}")
        return True

    def divine_protection(self):
        if self.divine_protection_cooldown > 0:
            print(f"Divine Protection is on cooldown for {self.divine_protection_cooldown} more turns!")
            return False
        heal_amount = 40
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} calls upon Divine Protection and heals for {heal_amount} HP!")
        print(f"Current health: {self.health}/{self.max_health}")
        self.divine_protection_cooldown = 5
        return True


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            # Special abilities menu based on character class
            if isinstance(player, Warrior):
                print("\n--- Warrior Abilities ---")
                print("1. Shield Bash (35 damage, stuns)")
                print("2. Berserker Rage (+15 attack power)")
                ability_choice = input("Choose ability (or 0 to cancel): ")
                if ability_choice == '1':
                    if not player.shield_bash(wizard):
                        continue
                elif ability_choice == '2':
                    if not player.berserker_rage():
                        continue
                else:
                    print("Cancelled.")
                    continue
            elif isinstance(player, Mage):
                print("\n--- Mage Abilities ---")
                print("1. Fireball (50 damage, 30 mana)")
                print("2. Mana Shield (Reduce next attack 50%, 40 mana)")
                print(f"Current Mana: {player.mana}/100")
                ability_choice = input("Choose ability (or 0 to cancel): ")
                if ability_choice == '1':
                    if not player.fireball(wizard):
                        continue
                elif ability_choice == '2':
                    if not player.mana_shield():
                        continue
                else:
                    print("Cancelled.")
                    continue
            elif isinstance(player, Archer):
                print("\n--- Archer Abilities ---")
                print("1. Poison Arrow (25 damage + poison)")
                print("2. Multi-Shot (3 arrows, 12 damage each)")
                ability_choice = input("Choose ability (or 0 to cancel): ")
                if ability_choice == '1':
                    if not player.poison_arrow(wizard):
                        continue
                elif ability_choice == '2':
                    if not player.multi_shot(wizard):
                        continue
                else:
                    print("Cancelled.")
                    continue
            elif isinstance(player, Paladin):
                print("\n--- Paladin Abilities ---")
                print("1. Holy Strike (30 damage + 15 heal)")
                print("2. Divine Protection (Heal 40 HP)")
                ability_choice = input("Choose ability (or 0 to cancel): ")
                if ability_choice == '1':
                    if not player.holy_strike(wizard):
                        continue
                elif ability_choice == '2':
                    if not player.divine_protection():
                        continue
                else:
                    print("Cancelled.")
                    continue
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)
            
            # Reduce cooldowns
            if isinstance(player, Warrior) and player.shield_bash_cooldown > 0:
                player.shield_bash_cooldown -= 1
            elif isinstance(player, Archer) and player.poison_arrow_cooldown > 0:
                player.poison_arrow_cooldown -= 1
            elif isinstance(player, Paladin) and player.divine_protection_cooldown > 0:
                player.divine_protection_cooldown -= 1

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()