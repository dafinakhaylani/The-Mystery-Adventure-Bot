import time
import random

def dramatic_print(text, delay=0.5):
    """Menampilkan teks dengan jeda untuk efek dramatis"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay / len(text))
    print()

SWORD_ASCII = """
    ⚔️  KEMENANGAN! ⚔️
    
    |
    |
   /|\ 
    | 
   / \
   
   Pedang cemerlang berkilau!
"""

SKULL_ASCII = """
    💀 KALAH! 💀
    
      ~~~
     /   \
    | O O |
     \ _ /
      |V|
      / \
      
   Nyawa habis...
"""

def show_status(name, nyawa, stage):
    """Menampilkan status nyawa dan stage pemain"""
    print(f"\n{'='*50}")
    print(f"Pemain: {name} | Nyawa: {nyawa} ❤️ | Stage: {stage}")
    print(f"{'='*50}\n")

def game_utama():
    dramatic_print("🎮 SELAMAT DATANG DI MYSTERY ADVENTURE BOX 🎮", 0.03)
    time.sleep(1)
    
    print("--- MEMULAI PETUALANGAN DIGITAL ---")
    nama = input("Siapa namamu? ")
    
    dramatic_print(f"\n✨ Mari dimulai, {nama}...", 0.05)
    time.sleep(1)
    
    nyawa = 100
    stage = 1
    
    # Story awal
    dramatic_print("\n📖 Anda terbangun di sebuah hutan misterius.", 0.04)
    time.sleep(0.5)
    dramatic_print("Dua jalan terbentang di hadapan Anda...\n", 0.04)
    time.sleep(1)
    
    while nyawa > 0:
        show_status(nama, nyawa, stage)
        
        # Stage 1: Pilihan Jalur Utama
        if stage == 1:
            dramatic_print("🌲 LEMBAH CODING atau ⛰️ GUNUNG BUG?", 0.04)
            print("\n1️⃣  Lembah Coding - Jalur mudah dengan kode sederhana")
            print("2️⃣  Gunung Bug - Jalur sulit dengan error misterius\n")
            
            choice = input("Pilihan Anda (1 atau 2)? ")
            
            if choice == "1":
                dramatic_print("\n✅ Anda memilih Lembah Coding!", 0.04)
                time.sleep(0.5)
                
                # Random event di Lembah
                random_event = random.randint(1, 3)
                if random_event == 1:
                    dramatic_print("\n🎉 Beruntung! Anda menemukan variable yang sempurna!", 0.04)
                    dramatic_print("Nyawa +10 ❤️\n", 0.04)
                    nyawa += 10
                elif random_event == 2:
                    dramatic_print("\n⚠�� Terjebak di infinite loop!", 0.04)
                    dramatic_print("Nyawa -20 ❤️\n", 0.04)
                    nyawa -= 20
                else:
                    dramatic_print("\n🤔 Menemukan dokumentasi yang membingungkan...", 0.04)
                    dramatic_print("Nyawa -10 ❤️\n", 0.04)
                    nyawa -= 10
                
                stage += 1
                
            elif choice == "2":
                dramatic_print("\n✅ Anda memilih Gunung Bug!", 0.04)
                time.sleep(0.5)
                
                # Random event di Gunung
                random_event = random.randint(1, 3)
                if random_event == 1:
                    dramatic_print("\n⚡ Kejutan! Bug kritis diselesaikan dengan elegan!", 0.04)
                    dramatic_print("Nyawa +15 ❤️\n", 0.04)
                    nyawa += 15
                elif random_event == 2:
                    dramatic_print("\n💥 Syntax error berkaskade menyerang!", 0.04)
                    dramatic_print("Nyawa -30 ❤️\n", 0.04)
                    nyawa -= 30
                else:
                    dramatic_print("\n🌋 Gunung tremor - pertarungan dengan stack overflow!", 0.04)
                    dramatic_print("Nyawa -25 ❤️\n", 0.04)
                    nyawa -= 25
                
                stage += 1
            else:
                dramatic_print("\n❌ Pilihan tidak valid! Nyawa -20 ❤️\n", 0.04)
                nyawa -= 20
        
        # Stage 2: Pilihan Database
        elif stage == 2:
            dramatic_print("🗄️ Anda menemukan Database Kuno...", 0.04)
            print("\n1️⃣  Query dengan SELECT yang aman")
            print("2️⃣  Gunakan SQL Injection untuk shortcut\n")
            
            choice = input("Pilihan Anda (1 atau 2)? ")
            
            if choice == "1":
                dramatic_print("\n✅ Keputusan bijak! Database terbuka dengan aman.", 0.04)
                random_bonus = random.randint(5, 20)
                dramatic_print(f"Nyawa +{random_bonus} ❤️\n", 0.04)
                nyawa += random_bonus
                stage += 1
            elif choice == "2":
                dramatic_print("\n⚠️ Peringatan! Ini adalah cara ilegal!", 0.04)
                dramatic_print("Nyawa -40 ❤️\n", 0.04)
                nyawa -= 40
            else:
                dramatic_print("\n❌ Pilihan tidak valid! Nyawa -20 ❤️\n", 0.04)
                nyawa -= 20
        
        # Stage 3: Boss Final
        elif stage == 3:
            dramatic_print("\n👹 BOSS AKHIR MUNCUL!", 0.03)
            dramatic_print("Seorang RuntimeError Legend menghadang jalan Anda!", 0.04)
            print("\n1️⃣  Hadapi dengan try-except")
            print("2️⃣  Jalankan kode tanpa proteksi\n")
            
            choice = input("Pilihan Anda (1 atau 2)? ")
            
            if choice == "1":
                dramatic_print("\n🎊 PERLAWANAN SEMPURNA!", 0.03)
                time.sleep(1)
                dramatic_print(SWORD_ASCII, 0.02)
                dramatic_print(f"\n🏆 SELAMAT {nama}! ANDA TELAH MEMENANGKAN GAME! 🏆\n", 0.04)
                dramatic_print(f"Total Nyawa Tersisa: {nyawa} ❤️", 0.04)
                break
            elif choice == "2":
                dramatic_print("\n💥 FATAL ERROR! Kode meledak!", 0.03)
                time.sleep(1)
                dramatic_print(SKULL_ASCII, 0.02)
                dramatic_print(f"\n💀 GAME OVER! {nama} telah dikalahkan!\n", 0.04)
                nyawa = 0
                break
            else:
                dramatic_print("\n❌ Pilihan tidak valid! Nyawa -20 ❤️\n", 0.04)
                nyawa -= 20
        
        # Cek nyawa
        if nyawa <= 0:
            print("\n" + "="*50)
            dramatic_print("💀 NYAWA HABIS! GAME OVER!", 0.04)
            print("="*50 + "\n")
            break
        
        time.sleep(1)
    
    # Pertanyaan Main Lagi
    while True:
        again = input("\n🎮 Ingin main lagi? (y/n): ").lower()
        if again == "y":
            print("\n" + "="*50)
            game_utama()
            break
        elif again == "n":
            dramatic_print("\n👋 Terima kasih telah bermain Mystery Adventure Box!", 0.04)
            dramatic_print("Sampai jumpa, petualang! ✨\n", 0.04)
            break
        else:
            dramatic_print("⚠️ Pilihan tidak valid! Ketik 'y' atau 'n'.\n", 0.03)

if __name__ == "__main__":
    game_utama()