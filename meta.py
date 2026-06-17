import os
import sys
import shutil

def print_logo():
    logo = """
██████╗ ███████╗ █████╗ ██████╗ ███████╗██████╗
╚════██╗██╔════╝██╔══██╗██╔══██╗██╔════╝██╔══██╗
 █████╔╝█████╗  ███████║██████╔╝█████╗  ██████╔╝
██╔═══╝ ██╔══╝  ██╔══██║██╔═══╝ ██╔══╝  ██╔══██╗
███████╗██║     ██║  ██║██║     ███████╗██║  ██║
╚══════╝╚═╝     ╚═╝  ╚═╝╚═╝     ╚══════╝╚═╝  ╚═╝
"""
    print("\033[91m" + logo + "\033[0m")
    print("\033[36m             @xrioio\033[0m")
    print("\033[97m   [ ANALYZE • EXTRACT • VERIFY ]\033[0m")

def find_file(filename):
    print(f"\033[93m[*] Mencari file '{filename}' di seluruh penyimpanan... Harap tunggu.\033[0m")
    # Kita cari di /sdcard (default Termux)
    for root, dirs, files in os.walk("/sdcard"):
        if filename in files:
            return os.path.join(root, filename)
    return None

def check_dependency():
    if not shutil.which("exiftool"):
        print("\033[93m[!] 'exiftool' tidak ditemukan.\033[0m")
        if input("[*] Install otomatis? (y/n): ").lower() == 'y':
            os.system("pkg install exiftool -y")
        else:
            sys.exit("\033[91m[-] Modul berhenti.\033[0m")

def run():
    os.system('clear')
    print_logo()
    check_dependency()

    user_input = input("\n\033[92m[*] Masukkan path atau nama file: \033[0m").strip().replace("'", "").replace('"', '')

    # Logika Cerdas: Cek apakah input itu path lengkap atau cuma nama file
    if os.path.exists(user_input):
        final_path = user_input
    else:
        # Kalau gak ketemu, coba cari otomatis di sdcard
        final_path = find_file(user_input)

    if final_path and os.path.exists(final_path):
        print(f"\n\033[96m[*] Target Ditemukan: {final_path}\033[0m\n")
        print("="*45)
        os.system(f"exiftool '{final_path}'")
        print("="*45)
    else:
        print("\n\033[91m[!] Error: File tidak ditemukan di manapun!\033[0m")

if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\n\033[91m[-] Keluar...\033[0m")
