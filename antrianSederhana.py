# Program: Sistem Antrian Sederhana
# Fitur: Tambah, Hapus, dan Tampilkan Antrian

# List untuk menyimpan data antrian
antrian = []

# Fungsi untuk menambahkan antrian
def tambah_antrian():
    nama = input("Masukkan nama atau nomor antrian: ")
    antrian.append(nama)
    print(f"'{nama}' telah ditambahkan ke dalam antrian.\n")

# Fungsi untuk menghapus antrian
def hapus_antrian():
    if len(antrian) == 0:
        print("Tidak ada antrian yang bisa dihapus.\n")
    else:
        keluar = antrian.pop(0)  # Hapus antrian pertama (FIFO)
        print(f"'{keluar}' telah dipanggil dan dihapus dari antrian.\n")

# Fungsi untuk menampilkan semua antrian
def tampilkan_antrian():
    if len(antrian) == 0:
        print("Tidak ada antrian saat ini.\n")
    else:
        print("Daftar Antrian Saat Ini:")
        for i, nama in enumerate(antrian, start=1):
            print(f"{i}. {nama}")
        print()

# Fungsi utama (menu)
def main():
    while True:
        print("=== SISTEM ANTRIAN SEDERHANA ===")
        print("1. Tambah Antrian")
        print("2. Hapus Antrian")
        print("3. Tampilkan Antrian")
        print("4. Keluar")
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            tambah_antrian()
        elif pilihan == "2":
            hapus_antrian()
        elif pilihan == "3":
            tampilkan_antrian()
        elif pilihan == "4":
            print("Terima kasih telah menggunakan sistem antrian!")
            break
        else:
            print("Pilihan tidak valid. Coba lagi.\n")

# Jalankan program
main()
