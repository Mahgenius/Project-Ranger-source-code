import random
import time
import os

YELLOW = '\033[93m' 
CYAN = '\033[96m' 
GREEN = '\033[92m' 
RED = '\033[91m'  
MAGENTA = '\033[35m' 
BLUE = '\033[94m' 
PURPLE = '\033[95m' 
GOLD = '\033[33m' 
ENDC = '\033[0m' 

def clear_terminal():
    
    if os.name == 'nt':
        _ = os.system('cls')  
    
    else:
        _ = os.system('clear') 

Base_Weapon_Damage = 10
DEFAULT_AMMO_CAPACITY = 10
AMMO_PER_RELOAD = 10

RARITY_COLORS = {
    "Common": YELLOW,
    "Uncommon": MAGENTA,
    "Rare": BLUE,
    "Epic": PURPLE,
    "Legendary": GOLD
}

WEAPON_BASE_DAMAGE = {
    "AK47": 15,
    "Kark98k": 25,
    "Plasma Cannon": 20,
    "Bow": 10,
    "Glock19": 8,
    "Desert Eagle": 18,
    "P90": 12,
    "AWM": 30
}

MACHETE_STATS = {
    "name": "Machete",
    "Damage_Mod": 5,
    "Miss_Chance": 10,
    "Defense_Penalty": 10
}

WEAPON_CLASSES = {
    "Common": {"damage_bonus": 0, "dismantle_parts": 1, "gacha_chance": 45, "upgrade_cost": 2, "next_class": "Uncommon"},
    "Uncommon": {"damage_bonus": 5, "dismantle_parts": 2, "gacha_chance": 30, "upgrade_cost": 4, "next_class": "Rare"},
    "Rare": {"damage_bonus": 15, "dismantle_parts": 5, "gacha_chance": 15, "upgrade_cost": 6, "next_class": "Epic"},
    "Epic": {"damage_bonus": 20, "dismantle_parts": 10, "gacha_chance": 7, "upgrade_cost": 8, "next_class": "Legendary"},
    "Legendary": {"damage_bonus": 35, "dismantle_parts": 20, "gacha_chance": 3, "upgrade_cost": 16, "next_class": None}
}


class ranger:
    def __init__(self, nama_senjata, kelas_senjata, health=100):
        self.senjata = nama_senjata
        self.kelas = kelas_senjata
        self.health = health
        self.damage = WEAPON_BASE_DAMAGE.get(nama_senjata, Base_Weapon_Damage) + WEAPON_CLASSES[kelas_senjata]["damage_bonus"]
        self.defense_boost = 0
        self.inventory = {"Bandage": 0, "Ammunition": 20, "Gold Coin": 10, "Weapon Parts": 0, "Food Scraps": 0}
        self.max_health = 100
        
        self.ammo = DEFAULT_AMMO_CAPACITY
        self.max_ammo = DEFAULT_AMMO_CAPACITY
        self.is_melee_mode = False

        self.miss_chance = 20
        self.defense_penalty = 1.0
        self.enemy_miss_boost = 0

    def update_stats_mode(self):
        if self.is_melee_mode:
            self.miss_chance = MACHETE_STATS["Miss_Chance"]
            self.defense_penalty = 1 + (MACHETE_STATS["Defense_Penalty"] / 100) 
            self.damage = MACHETE_STATS["Damage_Mod"] 
            print(f"!!! AMUNISI HABIS. Beralih ke {MACHETE_STATS['name']} (Damage: {self.damage}, Miss: {self.miss_chance}%, Penalty: {self.defense_penalty:.2f}x) !!!")
        else:
            self.miss_chance = 20
            self.defense_penalty = 1.0
            weapon_base = WEAPON_BASE_DAMAGE.get(self.senjata, Base_Weapon_Damage)
            self.damage = weapon_base + WEAPON_CLASSES[self.kelas]["damage_bonus"]

    def serang(self, target_enemy):
        self.update_stats_mode()
       
        if not self.is_melee_mode:
            if self.ammo <= 0:
                print("!!! Amunisi habis! Beralih ke Machete. Pilih aksi Serang lagi. !!!")
                self.is_melee_mode = True
                self.update_stats_mode()
                time.sleep(1.5)
                return 0
        
        if random.randint(1, 100) <= self.miss_chance:
            weapon_name = self.senjata if not self.is_melee_mode else MACHETE_STATS['name']
            print(f"[{weapon_name}] Gagal! Serangan Player **MISS**.")
            time.sleep(1.5)
            return 0

        damage_diberikan = random.randint(self.damage - 3, self.damage + 3)

        target_enemy.health -= damage_diberikan
        weapon_name = self.senjata if not self.is_melee_mode else MACHETE_STATS['name']
        print(f"[{weapon_name}] Player menyerang {target_enemy.nama}! {target_enemy.nama} menerima {damage_diberikan} kerusakan.")

        if not self.is_melee_mode:
            self.ammo -= 1
            print(f"Sisa Amunisi: {self.ammo}")

        if target_enemy.health < 0:
            target_enemy.health = 0
        
        print(f"Health {target_enemy.nama} sekarang: {target_enemy.health}")
        time.sleep(1.5)
        return damage_diberikan


    def reload(self):
        """Mengisi ulang amunisi senjata."""
        if self.ammo == self.max_ammo:
            print("Magazin sudah penuh.")
            time.sleep(1)
            return False

        ammo_needed = self.max_ammo - self.ammo
        ammo_to_take = min(ammo_needed, self.inventory["Ammunition"])

        if ammo_to_take > 0:
            self.inventory["Ammunition"] -= ammo_to_take
            self.ammo += ammo_to_take
        
            if self.is_melee_mode:
                self.is_melee_mode = False
                self.update_stats_mode()

            print(f"\n✅ Reload berhasil! Amunisi bertambah {ammo_to_take}.")
            print(f"Amunisi saat ini: {self.ammo}/{self.max_ammo}. Sisa Ammo di Inventory: {self.inventory['Ammunition']}")
            time.sleep(1.5)
            return True

        else:
            print("!!! Amunisi di Inventory habis. Tidak bisa Reload. !!!")
            time.sleep(1.5)
            return False


    def bertahan(self):
        self.enemy_miss_boost = 30
        print(f"Player mengambil posisi bertahan! Peluang serangan musuh **MISS** meningkat 30% di giliran ini.")    
        time.sleep(1)

    def kabur(self, target_enemy):
        peluang_kabur = random.random()

        if peluang_kabur > 0.6:
            print("Berhasil kabur dari pertarungan!")
            self.defense_boost = 0 
            return True
        else:
            print("Gagal kabur! Harus melanjutkan pertarungan.")
            time.sleep(1.5) 
            self.defense_boost = 0
            return False

    def heal(self):
        if self.inventory["Bandage"] > 0:
            self.inventory["Bandage"] -= 1
            heal_amount = random.randint(20, 35) 

            if self.health + heal_amount > self.max_health:
                heal_amount = self.max_health - self.health
            self.health += heal_amount
            print(f"\nPlayer menggunakan Bandage. Health pulih sebesar {heal_amount} point.")
            print(f"Health Player sekarang: {self.health}")
            print(f"Sisa Bandage: {self.inventory['Bandage']}")
            time.sleep(1.2)
        else:
            print("\n!!! Tidak punya Bandage yang tersisa !!!")
            time.sleep(1)    

class Enemy:
    def __init__(self, nama, health, damage):
        self.nama = nama
        self.health = health
        self.damage = damage
        self.miss_chance = 15

    def serang(self, target_ranger):

        total_miss_chance = self.miss_chance + target_ranger.enemy_miss_boost

        if random.randint(1, 100) <= self.miss_chance:
            print(f"{self.nama} menyerang, tapi serangannya **MISS**! (Peluang Miss: {total_miss_chance}%)")

            target_ranger.defense_boost = 0 
            target_ranger.enemy_miss_boost = 0

            time.sleep(2)
            return 0

        damage_dasar = random.randint(self.damage - 3, self.damage + 3)
        damage_reduction_multiplier = (1 - target_ranger.defense_boost)
        defense_penalty_multiplier = target_ranger.defense_penalty 
        damage_final = damage_dasar * (1 - target_ranger.defense_boost)
        damage_final = int(damage_final)

        target_ranger.health -= damage_final
        print(f"{self.nama} menyerang! Player menerima {damage_final} kerusakan.")

        if target_ranger.health < 0:
            target_ranger.health = 0

        target_ranger.defense_boost = 0
        target_ranger.enemy_miss_boost = 0

        print(f"Health player sekarang: {target_ranger.health}")
        time.sleep(2) 
        return damage_final

def drop_loot(player):
    """Menentukan dan menambahkan item loot secara acak ke inventory player."""
    loot_pool = {
        "Bandage": 100,
        "Ammunition": 67,
        "Gold Coin": 100,
        "Food Scraps": 87,
        "Weapon Parts": 45,
    }

    total_drops = random.randint(2, 6)
    print("\n[--- Loot Ditemukan ---]")

    for item, chance in loot_pool.items():
        if item == "Bandage":
            amount = 2
        elif random.randint(1, 100) <= chance:
            amount = 1
        else:
            amount = 0

        if amount > 0:
            if item in ["Bandage", "Weapon Parts"]:
                amount_received = 1
            elif item == "Ammunition":
                amount_received = random.randint(5, 15)
            elif item == "Gold Coin":
                amount_received = random.randint(2, 10)
            elif item == "Food Scraps":
                amount_received = random.randint(7, 12)

            player.inventory[item] += amount_received
            print(f"   + {amount_received}x {item}")
            
    time.sleep(1.5)

def manage_weapon(player, new_name, new_class):
    """Meminta player untuk memilih antara menggunakan senjata baru atau membongkarnya."""

    new_class_color = RARITY_COLORS.get(new_class, ENDC)

    print("\nPilihan Aksi Senjata Baru")
    print(f"1. Equip: Ganti senjata saat ini ({RARITY_COLORS.get(player.kelas, ENDC)}{player.senjata} - {player.kelas}{ENDC}) dengan {new_class_color}{new_name} ({new_class}){ENDC}.")
    print(f"2. Dismantle: Bongkar senjata {new_class_color}{new_name} ({new_class}){ENDC} dan dapatkan {WEAPON_CLASSES[new_class]['dismantle_parts']} Weapon Parts.")

    pilihan = input("Masukkan pilihan Anda (1/2): ")

    if pilihan == '1':
        player.senjata = new_name
        player.kelas = new_class
        weapon_base = WEAPON_BASE_DAMAGE.get(new_name, Base_Weapon_Damage)
        player.damage = weapon_base + WEAPON_CLASSES[new_class]["damage_bonus"]
        print(f"\n✅ Senjata {new_class_color}{new_name} ({new_class}){ENDC} berhasil di-equip.")
        print(f"Total Damage Player kini: {player.damage}")
        time.sleep(1.5)

    elif pilihan == '2':
        parts_gained = WEAPON_CLASSES[new_class]["dismantle_parts"]
        player.inventory["Weapon Parts"] += parts_gained
        print(f"\n🔧 Senjata dibongkar. Anda mendapatkan +{parts_gained} Weapon Parts.")
        print(f"Total Weapon Parts: {player.inventory['Weapon Parts']}")
        time.sleep(1.5)

    else:
        print("\n>> Pilihan tidak valid. Senjata dibongkar secara otomatis.")
        parts_gained = WEAPON_CLASSES[new_class]["dismantle_parts"]
        player.inventory["Weapon Parts"] += parts_gained
        time.sleep(1.5)

def Gacha_Pull(player):
    """Memungkinkan player menghabiskan Gold Coin untuk mendapatkan senjata atau loot."""
    COST = 10
    if player.inventory["Gold Coin"] < COST:
        print(f"\n!!! Gagal Gacha: Anda hanya memiliki {player.inventory['Gold Coin']} Gold Coin. Diperlukan {COST} Gold Coin. !!!")
        time.sleep(1.5)
        return

    player.inventory["Gold Coin"] -= COST
    print(f"\n>>> Melakukan Gacha... ({COST} Gold Coin terpotong)")
    time.sleep(2)

    if random.random() < 0.5:

        gacha_roll = random.randint(1, 100)
        cumulative_chance = 0
        new_class = "Common"

        for class_name, data in WEAPON_CLASSES.items():
            cumulative_chance += data["gacha_chance"]
            if gacha_roll <= cumulative_chance:
                new_class = class_name
                break

        new_weapon_name = random.choice(list(WEAPON_BASE_DAMAGE.keys()))
        weapon_base = WEAPON_BASE_DAMAGE.get(new_weapon_name, Base_Weapon_Damage)
        new_class_color = RARITY_COLORS.get(new_class, ENDC)

        print("="*30)
        print(f"Selamat!!! Anda Mendapatkan Senjata Baru: {new_class_color}{new_weapon_name} ({new_class}){ENDC}")
        print(f"Bonus Damage: +{WEAPON_CLASSES[new_class]['damage_bonus']} | Parts: {WEAPON_CLASSES[new_class]['dismantle_parts']}")
        print("="*30)
        time.sleep(1.5)

        manage_weapon(player, new_weapon_name, new_class)

    else:
        loot_keys = ["Bandage", "Ammunition", "Food Scraps"]
        loot_type = random.choice(loot_keys)

        if loot_type == "Bandage": amount = random.randint(1, 4)
        elif loot_type == "Ammunition": amount = random.randint(10, 30)
        elif loot_type == "Food Scraps": amount = random.randint(6, 14)

        player.inventory[loot_type] += amount
        print("="*40)
        print(f"🎁 Anda mendapatkan Loot: +{amount}x {loot_type}")
        print("="*40)
        time.sleep(2)

def start_battle(player, enemy):
    if player.ammo > 0:
        player.is_melee_mode = False
    player.update_stats_mode()

    print("\n" + "="*40)
    print(f"Health {enemy.nama}: {enemy.health}")
    print("="*40)

    while player.health > 0 and enemy.health > 0:
        player.update_stats_mode()

        current_weapon_display = MACHETE_STATS['name'] if player.is_melee_mode else player.senjata
        ammo_display = "N/A" if player.is_melee_mode else f"{player.ammo}/{player.max_ammo}"

        LENGTH_TURN = 21

        print(CYAN + "╔" + "═" * LENGTH_TURN + "╗" + ENDC)
        print(CYAN + "║" + GREEN + " --- Giliranmu --- " + " " * 2 + CYAN + "║" + ENDC) 
        print(CYAN + "╚" + "═" * LENGTH_TURN + "╝" + ENDC)
        print(f"Health Player: {player.health}")
        print(f"Health {enemy.nama}: {enemy.health}")
        print(f"Amunisi: {player.ammo}/{player.max_ammo}")
        print("Aksi:")
        print("1. Serang ")
        print("2. Bertahan")
        print("3. Kabur")
        print(f"4. Sembuhkan Diri (Bandage: {player.inventory['Bandage']})")
        print(f"5. Isi Ulang Senjata (Ammo di Inventory: {player.inventory['Ammunition']})")

        pilihan_aksi = input("pilih aksi (1/2/3/4/5): ")

        if pilihan_aksi == '1':
            clear_terminal()
            player.serang(enemy)
            time.sleep(1.2)
        elif pilihan_aksi == '2':
            clear_terminal()
            player.bertahan()
            time.sleep(1.2)
        elif pilihan_aksi == '3':
            clear_terminal()
            if player.kabur(enemy):
                time.sleep(1.2)
                return"kabur"
            time.sleep(1)
        elif pilihan_aksi == '4':
            clear_terminal()
            player.heal()
            continue
        elif pilihan_aksi == '5':
            clear_terminal()
            player.reload()
            continue
        else:
            clear_terminal()
            print("pilihan tidak valid")
            continue

        if enemy.health <= 0:
            print(f"\nSelamat! Kamu mengalahkan {enemy.nama}!")
            drop_loot(player)
            return "menang"

        LENGTH_ENEMY = 25

        print(CYAN + "╔" + "═" * LENGTH_ENEMY + "╗" + ENDC)
        print(CYAN + "║" + RED + " --- Giliran Musuh --- " + " " * 2 + CYAN + "║" + ENDC) 
        print(CYAN + "╚" + "═" * LENGTH_ENEMY + "╝" + ENDC)
        enemy.serang(player)

        if player.health <= 0:
            Game_over_text = "\nGame Over! Keluar dari program."
            print(RED + f" {Game_over_text}" + ENDC)
            return "kalah"

def craft_or_upgrade(player):
    clear_terminal()
    FRAME_LENGTH = 50
    
    print(CYAN + "╔" + "═" * FRAME_LENGTH + "╗" + ENDC)
    print(CYAN + "║" + YELLOW + " --- Crafting & Upgrade Menu ---" + " " * 18 + CYAN + "║" + ENDC)
    print(CYAN + "╚" + "═" * FRAME_LENGTH + "╝" + ENDC)

    print(f"\nInventori Saat Ini:")
    print(f"  {YELLOW}Food Scraps (Bahan Bandage){ENDC}: {player.inventory.get('Food Scraps', 0)}x (Perlu 5 Scraps per 1 Bandage)")
    print(f"  {PURPLE}Weapon Parts (Bahan Upgrade){ENDC}: {player.inventory.get('Weapon Parts', 0)}x")
    print(f"  {GREEN}Bandage{ENDC}: {player.inventory.get('Bandage', 0)}x")

    print("\nOpsi:")
    print("1. Craft Bandage (Perlu 5 Food Scraps)")
    print(f"2. Upgrade Senjata: {player.senjata} ({RARITY_COLORS.get(player.kelas, ENDC)}{player.kelas}{ENDC})")
    print("3. Kembali ke Menu Utama")

    pilihan = input("Pilih aksi (1/2/3): ")

    if pilihan == '1':
        SCRAP_COST = 5
        scraps = player.inventory.get("Food Scraps", 0)

        if scraps >= SCRAP_COST:
            player.inventory["Food Scraps"] -= SCRAP_COST
            player.inventory["Bandage"] += 1
            print(f"\n✅ Berhasil Craft 1 Bandage! Food Scraps berkurang 5.")
            print(f"Sisa Scraps: {player.inventory['Food Scraps']} | Total Bandage: {player.inventory['Bandage']}")
        else:
            print(f"\n!!! Gagal Craft: Food Scraps tidak cukup. Perlu {SCRAP_COST}, Anda hanya punya {scraps}. !!!")
        time.sleep(2)
        clear_terminal()
        return

    elif pilihan == '2':
        current_class = player.kelas
        upgrade_data = WEAPON_CLASSES.get(current_class)
        
        if not upgrade_data or upgrade_data.get('next_class') is None:
            print(f"\n!!! Upgrade Gagal: {player.senjata} ({current_class}) sudah mencapai rarity tertinggi ({GOLD}Legendary{ENDC}). !!!")
            time.sleep(2)
            clear_terminal()
            return
        
        next_class = upgrade_data['next_class']
        cost = upgrade_data['upgrade_cost']
        parts = player.inventory.get("Weapon Parts", 0)
        
        print(f"\nUpgrade {player.senjata} dari {RARITY_COLORS.get(current_class, ENDC)}{current_class}{ENDC} ke {RARITY_COLORS.get(next_class, ENDC)}{next_class}{ENDC}.")
        print(f"Biaya Upgrade: {cost} Weapon Parts. Anda punya: {parts} Parts.")

        if parts >= cost:
            konfirmasi = input("Konfirmasi upgrade? (y/n): ")
            if konfirmasi.lower() == 'y':
                player.inventory["Weapon Parts"] -= cost
                player.kelas = next_class
                
                weapon_base = WEAPON_BASE_DAMAGE.get(player.senjata, Base_Weapon_Damage)
                player.damage = weapon_base + WEAPON_CLASSES[player.kelas]["damage_bonus"]

                print(f"\n✨ Upgrade Berhasil! Senjata Anda kini {RARITY_COLORS.get(next_class, ENDC)}{next_class}{ENDC}.")
                print(f"Damage baru: {player.damage}. Sisa Weapon Parts: {player.inventory['Weapon Parts']}.")
            else:
                print("\nUpgrade dibatalkan.")
        else:
            print(f"\n!!! Gagal Upgrade: Weapon Parts tidak cukup. Perlu {cost} Parts. !!!")
        
        time.sleep(2)
        clear_terminal()
        return

    elif pilihan == '3':
        clear_terminal()
        return
        
    else:
        print("\nPilihan tidak valid. Kembali ke menu utama.")
        time.sleep(1)
        clear_terminal()
        return


def main():
    player1 = ranger("Bow", "Common", health=100) 
    player1.inventory["Food Scraps"] = 10 
    player1.inventory["Weapon Parts"] = 1
    location = "Lobby Awal"

    LENGTH = 39
    print(CYAN + "╔" + "═" * LENGTH + "╗" + ENDC)
    print(CYAN + "║" + YELLOW + " Selamat Datang di Game Ranger! " + CYAN + " " * 7 + "║" + ENDC) 
    print(CYAN + "║" + " " * LENGTH + "║" + ENDC)
    print(CYAN + "║" + " kamu akan bermain sebagai The Ranger " + " "* 1 + "║" + ENDC) 
    print(CYAN + "╚" + "═" * LENGTH + "╝" + ENDC)

    while True:
        player1.update_stats_mode()

        FRAME_LENGTH = 102 
        
        print(CYAN + "╔" + "═" * FRAME_LENGTH + "╗" + ENDC)
        print(CYAN + "║" + YELLOW + " --- Status Pemain ---" + " " * 80 + CYAN + "║" + ENDC)
        
        location_text = f"Lokasi saat ini: {location}"
        print(CYAN + f"║ {location_text}" + " " * (FRAME_LENGTH - 1 - len(location_text)) + CYAN + "║" + ENDC)
        
        health_color = RED if player1.health <= 30 else GREEN
        health_display = f"Health = {health_color}{player1.health}{ENDC}"
        print(CYAN + f"║ {health_display}" + " " * (FRAME_LENGTH - 1 - len(health_display)) + CYAN + "         ║" + ENDC)
        
        weapon_color = RARITY_COLORS.get(player1.kelas, ENDC)
        weapon_text_display = f"Senjata Jarak Jauh = {player1.senjata} ({weapon_color}{player1.kelas}{ENDC})"
        raw_weapon_text_len = len(f"Senjata Jarak Jauh = {player1.senjata} ({player1.kelas})")
        print(CYAN + "║ " + weapon_text_display + " " * (FRAME_LENGTH - 1 - raw_weapon_text_len - 0) + CYAN + "║" + ENDC) 
        
        active_text = f"Senjata Aktif: {'Machete' if player1.is_melee_mode else player1.senjata}"
        print(CYAN + f"║ {active_text}" + " " * (FRAME_LENGTH - 1 - len(active_text)) + CYAN + "║" + ENDC)
        
        ammo_text = f"Amunisi: {player1.ammo}/{player1.max_ammo} | Damage: {player1.damage}"
        print(CYAN + f"║ {ammo_text}" + " " * (FRAME_LENGTH - 1 - len(ammo_text)) + CYAN + "║" + ENDC)
        
        inventory_text = f"Inventory: {player1.inventory}"
        padding = max(0, FRAME_LENGTH - 1 - len(inventory_text))
        print(CYAN + f"║ {inventory_text}" + " " * padding + CYAN + "║" + ENDC)

        print(CYAN + "╚" + "═" * FRAME_LENGTH + "╝" + ENDC)
        

        if player1.health <= 0:
            Game_over_text = "\nGame Over! Keluar dari program."
            print(RED + f" {Game_over_text}" + ENDC)
            break

        print("\nMenu:")
        print("1. Maju ke Ruangan Berikutnya (Temui Musuh Baru)")
        print(f"2. Gacha (10 Gold Coin - Tersedia: {player1.inventory['Gold Coin']} Coin)")
        print("3. Crafting & Upgrade (Food Scraps & Weapon Parts)") 
        print("4. Keluar Program")

        pilihan = input("Masukkan pilihan Anda (1/2/3/4): ")

        if pilihan == '1':
            location_list = ["Hutan Mati", "Gua Tersembunyi", "Pabrik Tua", "Gurun Pasir","Kota Mati", "Hutan rimba"]
            location = random.choice(location_list)

            enemy_name = random.choice(["Bandit", "Madman", "Gangster", "Teroris", "Tentara Bayaran"])
            enemy_health = random.randint(30, 60)
            enemy_damage = random.randint(10, 15)

            current_enemy = Enemy(enemy_name, enemy_health, enemy_damage)

            LENGTH_LOCATION = 25

            print(CYAN + "╔" + "═" * LENGTH_LOCATION + "╗" + ENDC)
            print(CYAN + "║" + YELLOW + " --- Pindah Lokasi --- " + " " * 2 + CYAN + "║" + ENDC) 
            print(CYAN + "╚" + "═" * LENGTH_LOCATION + "╝" + ENDC)
            print(f"Kamu maju ke {location}.")
            time.sleep(1.5)
            
            print(f"!!! Kamu bertemu dengan {current_enemy.nama} !!!")
            time.sleep(1.5)

            battle_result = start_battle(player1, current_enemy)
 
            if battle_result == "menang":
                print(f"Selamat! Kamu membersihkan {location}.")
                clear_terminal()

            elif battle_result == "kalah":
                print(f"Gagal dalam misi. Silakan coba lagi!")
                break
                
            elif battle_result == "kabur":
                print(f"Meninggalkan {location} dan kembali ke menu kontrol.")
                clear_terminal()

        elif pilihan == '2':
            Gacha_Pull(player1)
            clear_terminal()
            
        elif pilihan == '3': 
            craft_or_upgrade(player1)
            
        elif pilihan == '4':
            print("\nTerimakasih telah bermain!")
            break
        
        else:
            print("\n>> Pilihan tidak dikenal. Silakan pilih 1, 2, 3, atau 4.")
            time.sleep(1)
            clear_terminal()
         
if __name__ == "__main__":
    main()
