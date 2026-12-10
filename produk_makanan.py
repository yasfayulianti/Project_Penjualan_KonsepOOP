from datetime import date
from produk import Produk

class ProdukMakanan(Produk):
    def __init__(self,kode_produk, nama, harga, stok, expiry_date):
        super().__init__(kode_produk, nama, harga, stok)
        self.__expiry_date = expiry_date

    def info_expiry(self):
        if self.__expiry_date < date.today():
            return "Produk sudah kadaluwarsa"
        return f"Expiry {self.__expiry_date}"

    def expiry_date(self):
        return self.__expiry_date

    # Mengambil informasi umum dari superclass.
    def tampilkan_info(self):
        info_dasar = super().tampilkan_info()
    # Menambahkan informasi khusus produk makanan
        return info_dasar + " | " + self.info_expiry()  