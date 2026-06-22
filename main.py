from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp
    @abstractmethod
    def attack_enemy(self):
        pass
    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return self.base_hp + other.base_hp
        return NotImplemented

class Warrior(BaseCharacter):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength
    def attack_enemy(self):
        return self.strength * 2.5

class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Spellblade(Warrior, MagicalStance):
    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)
    def attack_enemy(self):
        warrior_damage = Warrior.attack_enemy(self)
        magical_damage = MagicalStance.attack_enemy(self)
        return warrior_damage + magical_damage

class VolcanoZone:
    def activate_buff(self, character):
        print("[Môi trường] Kích hoạt vùng Núi Lửa (VolcanoZone)!")
        if hasattr(character, 'strength'):
            old_strength = character.strength
            character.strength += 10
            print(f" -> Sức mạnh (Strength) tăng: {old_strength} -> {character.strength}")
        else:
            print(" -> Nhân vật không có thuộc tính 'strength' để buff.")
            
def apply_battleground_effect(environment, character):
        environment.activate_buff(character)

def main():
    current_hero = None
    while True:
        print("\n--- MENU HỆ THỐNG RPG ---")
        print("1. Khởi tạo Ma kiếm sĩ (Spellblade)")
        print("2. Giao tranh & Kích hoạt hiệu ứng môi trường")
        print("3. Thoát")
        choice = input("Chọn chức năng (1-3): ")
        match choice:
            case "1":
                try:
                    hp = float(input("Nhập lượng Máu (HP): "))
                    strength = float(input("Nhập Sức mạnh (Strength): "))
                    current_hero = Spellblade(hp, strength)
                    print("\n[Hệ thống] Khởi tạo nhân vật Spellblade thành công!")
                    total_hp = current_hero + current_hero
                    print(f" Tổng HP tích lũy khi tự cộng hưởng: {total_hp}")
                    print(" Thứ tự kế thừa: ")
                    for cls in Spellblade.__mro__:
                        print(f"    - {cls}")
                except ValueError:
                    print("Vui lòng nhập số hợp lệ!")

            case "2":
                if current_hero is None:
                    print("Chưa khởi tạo nhân vật")
                else:
                    print("\n--- BẮT ĐẦU GIAO TRANH ---")
                    damage = current_hero.attack_enemy()
                    print(f"[Tấn công] Spellblade gây tổng sát thương: {damage}")
                    volcano = VolcanoZone()
                    apply_battleground_effect(volcano, current_hero)

            case "3":
                print("Thoát")
                break

            case _: 
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()