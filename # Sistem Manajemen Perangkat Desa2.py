# Program PBO Manajemen Perangkat Desa

class PerangkatDesa:
    def __init__(self, nip, nama, jabatan, alamat, gaji):
        self.nip = nip
        self.nama = nama
        self.jabatan = jabatan
        self.alamat = alamat
        self.gaji = gaji

    def tampilkan_info(self):
        print(f"NIP     : {self.nip}")
        print(f"Nama    : {self.nama}")
        print(f"Jabatan : {self.jabatan}")
        print(f"Alamat  : {self.alamat}")
        print(f"Gaji    : Rp {self.gaji}")
        print("-" * 30)


class ManajemenDesa:
    def __init__(self):
        self.data_perangkat = []

    def tambah_perangkat(self):
        print("\n=== Tambah Data Perangkat Desa ===")
        nip = input("Masukkan NIP: ")
        nama = input("Masukkan Nama: ")
        jabatan = input("Masukkan Jabatan: ")
        alamat = input("Masukkan Alamat: ")
        gaji = int(input("Masukkan Gaji: "))

        perangkat = PerangkatDesa(nip, nama, jabatan, alamat, gaji)
        self.data_perangkat.append(perangkat)
        print("✅ Data berhasil ditambahkan!")

    def tampilkan_semua(self):
        print("\n=== Data Perangkat Desa ===")
        if len(self.data_perangkat) == 0:
            print("⚠️ Data masih kosong!")
        else:
            for i, perangkat in enumerate(self.data_perangkat, start=1):
                print(f"\nData ke-{i}")
                perangkat.tampilkan_info()

    def cari_perangkat(self, nip):
        for perangkat in self.data_perangkat:
            if perangkat.nip == nip:
                return perangkat
        return None

    def edit_perangkat(self):
        print("\n=== Edit Data Perangkat ===")
        nip = input("Masukkan NIP yang ingin diedit: ")
        perangkat = self.cari_perangkat(nip)

        if perangkat:
            print("Masukkan data baru:")
            perangkat.nama = input("Nama baru: ")
            perangkat.jabatan = input("Jabatan baru: ")
            perangkat.alamat = input("Alamat baru: ")
            perangkat.gaji = int(input("Gaji baru: "))
            print("✅ Data berhasil diperbarui!")
        else:
            print("❌ Data tidak ditemukan!")

    def hapus_perangkat(self):
        print("\n=== Hapus Data Perangkat ===")
        nip = input("Masukkan NIP yang ingin dihapus: ")
        perangkat = self.cari_perangkat(nip)

        if perangkat:
            self.data_perangkat.remove(perangkat)
            print("✅ Data berhasil dihapus!")
        else:
            print("❌ Data tidak ditemukan!")


# ================================
# Program Utama (Main)
# ================================

def main():
    sistem = ManajemenDesa()

    while True:
        print("\n==============================")
        print(" SISTEM MANAJEMEN PERANGKAT DESA ")
        print("==============================")
        print("1. Tambah Data Perangkat")
        print("2. Tampilkan Semua Data")
        print("3. Edit Data Perangkat")
        print("4. Hapus Data Perangkat")
        print("5. Keluar")
        print("==============================")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            sistem.tambah_perangkat()
        elif pilihan == "2":
            sistem.tampilkan_semua()
        elif pilihan == "3":
            sistem.edit_perangkat()
        elif pilihan == "4":
            sistem.hapus_perangkat()
        elif pilihan == "5":
            print("👋 Terima kasih! Program selesai.")
            break
        else:
            print("⚠️ Pilihan tidak valid!")


# Jalankan program
if __name__ == "__main__":
    main()
