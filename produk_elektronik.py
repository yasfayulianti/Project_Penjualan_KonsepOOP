from produk import Produk

class ProdukElektronik(Produk):
    def __init__(self,kode_produk, nama, harga, stok, garansi_bulan):
        super().__init__(kode_produk, nama, harga, stok)
        if garansi_bulan < 0:
            raise ValueError("Garansi tidak valid")
        self.__garansi_bulan = garansi_bulan

    def info_garansi(self):
        return f"Garansi {self.__garansi_bulan} bulan"

    def garansi_bulan(self):
        return self.__garansi_bulan

    # Mengambil informasi umum dari superclass.
    def tampilkan_info(self):
        info_dasar = super().tampilkan_info()
    # Menambahkan informasi khusus produk elektronik.
        return info_dasar + " | " + self.info_garansi()
    
    