from produk import Produk

class ProdukBuku(Produk):
    def __init__(self,kode_produk, nama, harga, stok, kategori):
        super().__init__(kode_produk, nama, harga, stok)
        if not isinstance(kategori, str):
            raise ValueError("Kategori tidak valid")
        self.__kategori = kategori

    def info_kategori(self):
        return f"Kategori {self.__kategori}"

    # Mengambil informasi umum dari superclass.
    def tampilkan_info(self):
        info_dasar = super().tampilkan_info()

    # Menambahkan informasi khusus produk buku.
        return info_dasar + " | " + self.info_kategori()  