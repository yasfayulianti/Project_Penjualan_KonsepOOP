class Produk:
    def __init__(self, kode_produk, nama, harga, stok):
        if harga < 0 or stok < 0:
            raise ValueError("Harga/stok tidak valid")
        self.kode_produk = kode_produk
        self.nama = nama
        self.__harga = harga
        self.__stok = stok

    def get_harga(self):
        return self.__harga
        
    def get_stok(self):
        return self.__stok
        
    def tampilkan_info(self):
        print("Kode                      :", self.kode_produk)
        print("Nama                      :", self.nama)
        print("Harga                     :", self.__harga)
        print("Stok                      :", self.__stok)

        
    def tambah_stok(self, jumlah):
        if jumlah <= 0:
             return False
        self.__stok += jumlah
        return True

    def kurangi_stok(self, jumlah):
        if jumlah <= 0 or jumlah > self.__stok:
             return False
        self.__stok -= jumlah
        return True
        

    def hitung_nilai_stok(self):
            return self.__harga * self.__stok


    def ubah_harga(self, harga_baru):
         if harga_baru < 0: 
              return False
         self.__harga = harga_baru
         return True

    def tampilkan_info(self):
         return self.nama + " | Rp" + str(self.get_harga()) + " | Stok: " + str(self.get_stok())