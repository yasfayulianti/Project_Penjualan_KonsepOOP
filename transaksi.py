class Transaksi:
    def __init__(self,kode_transaksi,pelanggan):
        self.kode_transaksi = kode_transaksi
        self.pelanggan = pelanggan
        self.__items = []
        self.__selesai = False

    def tambah_item(self,produk, jumlah):
        if self.__selesai or jumlah <= 0:
            return False
        for item in self.__items:
            if item[0] is produk:
                if item[1] + jumlah > produk.get_stok():
                    return False
                item[1] += jumlah
                return True
        if jumlah > produk.get_stok():
            return False
        self.__items.append([produk,jumlah])
        return True

    def get_total(self):
        total = 0
        for produk, jumlah in self.__items:
            total += produk.get_harga()*jumlah
        return total

    def tampilkan_rincian(self):
        print("Transaksi:", self.kode_transaksi)
        print("Pelanggan", self.pelanggan.nama)
        for produk, jumlah in self.__items:
            subtotal = produk.get_harga()*jumlah
            print(produk.nama,":", jumlah,
                  "x", produk.get_harga(), "=", subtotal)   
        print("TOTAL:", self.get_total())

    def checkout(self):
        if self.__selesai or not self.__items:
            return False
        # Tahap A : validasi semua item
        for produk, jumlah in self.__items:
            if jumlah > produk.get_stok():
                return False
        # Tahap B : jalankan jika semuanya aman
        for produk, jumlah in self.__items:
            produk.kurangi_stok(jumlah)
        self.__selesai = True
        return True

  def hitung_total_bayar(harga = 5000, jumlah = 1)
      return harga*jumlah
