class Barang:
    def __init__(self, nama, stok):
        self.nama = nama
        self.stok = stok

    def tampilkan_info(self):
        print(f"Nama Barang : {self.nama}")
        print(f"Stok        : {self.stok}")


class Elektronik(Barang):
    def __init__(self, nama, stok, garansi):
        super().__init__(nama, stok)
        self.garansi = garansi

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Garansi     : {self.garansi} Tahun")


class Makanan(Barang):
    def __init__(self, nama, stok, tanggal_kadaluarsa):
        super().__init__(nama, stok)
        self.tanggal_kadaluarsa = tanggal_kadaluarsa

    def tampilkan_info(self):
        super().tampilkan_info()
        print(f"Kadaluarsa  : {self.tanggal_kadaluarsa}")


# Objek
barang1 = Elektronik("Laptop", 10, 2)
barang2 = Makanan("Roti", 50, "10 Juni 2026")
barang3 = Barang("Buku", 20)
# Subtyping
daftar_barang = [barang1, barang2, barang3]

for barang in daftar_barang:
    print("\n=== DATA BARANG ===")
    barang.tampilkan_info()