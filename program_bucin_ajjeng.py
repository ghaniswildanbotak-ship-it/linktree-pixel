# program_bucin_ajjeng.py
# Versi khusus: Ajjeng 💖

import time, random, json, textwrap
from datetime import datetime

FAV_FILE = "bucin_ajjeng_favorites.json"

QUOTES = [
    "Ajjeng, senyummu itu kayak kopi pagi, bikin semangat seharian.",
    "Kalau setiap rindu bisa berubah jadi bunga, mungkin taman itu sudah penuh dengan nama Ajjeng.",
    "Ajjeng, kamu tuh definisi sederhana dari kebahagiaan yang ribet aku cari.",
    "Aku nggak tau apa itu cinta sejati, tapi setiap aku mikir Ajjeng, rasanya kayak pulang.",
    "Ajjeng, tiap detik tanpa kamu kayak playlist tanpa musik — hampa."
]

POEMS = [
    "Ajjeng, kamu tahu?\nNamamu sesederhana hujan,\ntapi selalu bisa menenangkan.",
    "Ada kamu di antara jarak,\ndan namamu di setiap detak.\nAjjeng, aku rindu yang tak sempat pulang.",
    "Ajjeng tersenyum, dunia ikut terang,\nkalau Ajjeng sedih, langit pun ikut muram.\nJadi, tetap bahagia ya, Ajjeng."
]

def slow_print(text, delay=0.02):
    for c in text:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

def love_meter(name="Kamu", crush="Ajjeng"):
    random.seed(name + crush + str(datetime.now().date()))
    score = random.randint(50, 100)
    if score > 90:
        status = "Cinta kalian abadi 💞"
    elif score > 75:
        status = "Cocok banget, tinggal jadian 💖"
    elif score > 60:
        status = "Lumayan serasi 😍"
    else:
        status = "Masih butuh perjuangan 💪"
    return score, status

def heart_animation():
    heart = [
        "  **   **  ",
        " ****** ****** ",
        "*",
        " ************* ",
        "   *********   ",
        "     *****     ",
        "      ***      ",
        "       *       "
    ]
    for _ in range(3):
        print("\n".join(heart))
        time.sleep(0.5)
        print("\033c", end="")  # clear screen effect

def main():
    slow_print("=== Program Bucin Ajjeng 💖 ===\n", 0.01)
    name = input("Masukkan nama kamu: ").strip() or "Kamu"

    while True:
        print("\nMenu:")
        print("1) Quote buat Ajjeng")
        print("2) Puisi untuk Ajjeng")
        print("3) Love Meter kamu & Ajjeng")
        print("4) Animasi Hati 💞")
        print("5) Keluar")
        choice = input("Pilih (1-5): ").strip()

        if choice == "1":
            q = random.choice(QUOTES)
            print("\n💌 Quote buat Ajjeng:\n")
            slow_print(textwrap.fill(q, 60), 0.02)
        elif choice == "2":
            p = random.choice(POEMS)
            print("\n📜 Puisi untuk Ajjeng:\n")
            slow_print(p, 0.02)
        elif choice == "3":
            score, status = love_meter(name, "Ajjeng")
            print(f"\n💘 Love Meter {name} ❤ Ajjeng = {score}%")
            print(status)
        elif choice == "4":
            print("💓 Animasi cinta untuk Ajjeng 💓")
            heart_animation()
        elif choice == "5":
            print("\nDadah! Jangan lupa bilang ke Ajjeng ya 💐")
            break
        else:
            print("Pilihan tidak valid!")

if _name_ == "_main_":
    main()