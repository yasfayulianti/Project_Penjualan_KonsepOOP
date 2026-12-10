from produk import Produk

class ProdukPakaian(Produk):
    def __init__(self,kode_produk, nama, harga, stok, ukuran):
        super().__init__(kode_produk, nama, harga, stok)
        if ukuran not in ("S", "M", "L", "XL"):
            raise ValueError("Ukuran tidak valid")
        self.__ukuran = ukuran

    def info_ukuran(self):
        return f"Ukuran {self.__ukuran}"


    # Mengambil informasi umum dari superclass.
    def tampilkan_info(self):
        info_dasar = super().tampilkan_info()

    # Menambahkan informasi khusus produk pakaian.
        return info_dasar + " | " + self.info_ukuran()  