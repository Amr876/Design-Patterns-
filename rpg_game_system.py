from abc import ABC, abstractmethod

 
# OBSERVER PATTERN (Subject)

class Character(ABC):
    _next_id = 1

    def __init__(self):
        self.character_id = f"CHAR-{Character._next_id:04d}"
        Character._next_id += 1
        self._status = "Alive"
        self._observers = []

    def add_observer(self, observer):
        self._observers.append(observer)

    def remove_observer(self, observer):
        self._observers.remove(observer)

    def notify_observers(self):
        for obs in self._observers:
            obs.update(self.character_id, self._status)

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
        print(f"\n[{self.character_id}] Status updated to '{value}'.")
        self.notify_observers()

    @abstractmethod
    def spawn(self):
        pass

    @abstractmethod
    def get_class_type(self):
        pass

class WarriorCharacter(Character):
    def get_class_type(self):
        return "Warrior"
    def spawn(self):
        print(f"[{self.character_id}] Warrior spawned. Equipped with heavy armor and a broadsword.")

class MageCharacter(Character):
    def get_class_type(self):
        return "Mage"
    def spawn(self):
        print(f"[{self.character_id}] Mage spawned. Equipped with robes and a magical staff.")

class RogueCharacter(Character):
    def get_class_type(self):
        return "Rogue"
    def spawn(self):
        print(f"[{self.character_id}] Rogue spawned. Equipped with leather armor and twin daggers.")


#  FACTORY METHOD PATTERN
class CharacterFactory(ABC):
    @abstractmethod
    def create_character(self):
        pass

    def spawn_character(self):
        character = self.create_character()
        character.spawn()
        GameDatabase.get_instance().save_character(character)
        return character

class WarriorFactory(CharacterFactory):
    def create_character(self):
        return WarriorCharacter()

class MageFactory(CharacterFactory):
    def create_character(self):
        return MageCharacter()

class RogueFactory(CharacterFactory):
    def create_character(self):
        return RogueCharacter()


#  OBSERVER PATTERN (Observers)
class Observer(ABC):
    @abstractmethod
    def update(self, character_id, new_status):
        pass

class PlayerObserver(Observer):
    def __init__(self, player_name):
        self.player_name = player_name

    def update(self, character_id, new_status):
        print(f"  [Player Screen - {self.player_name}]: Your character {character_id} is now '{new_status}'.")

class GameMasterObserver(Observer):
    def __init__(self, server_name):
        self.server_name = server_name

    def update(self, character_id, new_status):
        print(f"  [Server Log - {self.server_name}]: Character {character_id} state changed to '{new_status}'.")


# SINGLETON PATTERN
class GameDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._characters = []
            print("[System] Game Database Initialized.")
        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()

    def save_character(self, character):
        self._characters.append(character)
        print(f"[System] Saved character {character.character_id} to database.")

    def show_all(self):
        print("\n=== All Characters in World ===")
        for char in self._characters:
            print(f"  {char.character_id}  |  Class: {char.get_class_type()}  |  Status: {char.status}")
        print("===============================")


def main():
    db1 = GameDatabase.get_instance()
    db2 = GameDatabase.get_instance()
    print(f"\nSingleton check - db1 is db2: {db1 is db2}")

    player1 = PlayerObserver("Ahmed")
    player2 = PlayerObserver("Mahmoud")
    gm = GameMasterObserver("EU-West-1")

    print("\n--- Spawning Characters ---")
    warrior = WarriorFactory().spawn_character()
    warrior.add_observer(player1)
    warrior.add_observer(gm)

    mage = MageFactory().spawn_character()
    mage.add_observer(player2)
    mage.add_observer(gm)

    rogue = RogueFactory().spawn_character()
    rogue.add_observer(PlayerObserver("Nour"))
    rogue.add_observer(gm)

    print("\n--- Updating Character Statuses (Combat) ---")
    warrior.status = "In Combat"
    mage.status = "Casting Spell"
    rogue.status = "Stealthed"
    warrior.status = "Low Health"
    mage.status = "Out of Mana"
    warrior.status = "Defeated"

    db1.show_all()

if __name__ == "__main__":
    main()
