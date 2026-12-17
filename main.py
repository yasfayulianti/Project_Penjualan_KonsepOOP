from datetime import date
from produk import Produk
from pelanggan import Pelanggan
from transaksi import Transaksi
from produk_elektronik import ProdukElektronik
from produk_pakaian import ProdukPakaian
from produk_buku import ProdukBuku
from produk_makanan import ProdukMakanan
from pembayaran import PembayaranTunai
from pembayaran import PembayaranQR

produk1 = Produk("P001", "Keyboard", 250000, 10)
produk2 = Produk("P002", "Mouse", 100000, 6)
produk3 = ProdukElektronik("P003", "Laptop", 15000000, 5, 12)
produk4 = ProdukPakaian("P004", "Dress", 100000, 20, "M")
produk5 = ProdukBuku("P005", "Novel", 50000, 30, "Fiksi")
produk6 = ProdukMakanan("P006", "Mie", 3000, 50, date(2024, 12, 31)) # Produk kadaluwarsa
produk7 = ProdukMakanan("P007", "Snack", 5000, 100, date(2027, 1, 1))

pelanggan1 = Pelanggan("A001", "Yasfa", "088111", "yasfa@gmail.com")
pelanggan2 = Pelanggan("A002", "Zia", "088222", "zia@gmail.com")


print("\n---- INFO PRODUK ----")
print("Kurangi Stok Produk1      :",produk1.kurangi_stok(2))
print("Stok Sekarang             :", produk1.get_stok())
print("\n        INFO PRODUK 1" )
produk1.tampilkan_info()

print("\n       " )
print("Ubah Harga Prouk 2        :", produk2.ubah_harga(110000))
print("Harga Sekarang            :", produk2.get_harga()) 
print("Hitung Nilai              :", produk2.hitung_nilai_stok())
print("\n        INFO PRODUK 2" )
produk2.tampilkan_info()


print("\n---- INFO PELANGGAN  ----")
print("Ubah Telepon Pelanggan1   :", pelanggan1.ubah_telepon("088333"))
print("Tambah Poin               :", pelanggan1.tambah_poin(5))
print("\n        INFO PELANGGAN 1" )
pelanggan1.tampilkan_info()

print("\n       " )
print("Ubah Email Invalid        :", pelanggan2.ubah_email("zia11gmail.com"))  # Ubah Email Invalid, tidak ada @ (False)
print("Email Tetap               :", pelanggan2.ubah_email("zia11@gmail.com")) # Email sudah diubah (True)
print("Email Sekarang            :", pelanggan2.get_email())
print("Tambah Poin               :", pelanggan2.tambah_poin(2))
print("\n       INFO PELANGGAN 2" )
pelanggan2.tampilkan_info()

print("\n---- INFO TRANSAKSI ----")
print("\n       INFO TRANSAKSI 1" )
belanja = Transaksi("TR001", pelanggan1)
print("\nTambah Keyboard 2         :", belanja.tambah_item(produk1,2))
print("Tambah Mouse 4            :", belanja.tambah_item(produk2,4))
print("Tambah Keyboard 3         :", belanja.tambah_item(produk1,0)) # Jumlah 0 ditolak, isi keranjang tidak berubah (False)
print("Total Pembayaran          :", belanja.get_total())
belanja.tampilkan_rincian()
print("Stok Sebelum              :", produk1.get_stok(), produk2.get_stok())
print("Status Checkout           :", belanja.checkout())
print("Checkout ulang            :", belanja.checkout())  #Checkout ulang (False)



print("\n       INFO TRANSAKSI 2" )
belanja = Transaksi("TR002", pelanggan2)
print("\nTambah Keyboard 3         :", belanja.tambah_item(produk1,3))
print("Tambah Mouse 4            :", belanja.tambah_item(produk2,4))  # Jumlah melebihi stok (False)
print("Tambah Mouse 2            :", belanja.tambah_item(produk2,2))  # Produk yg sama ditambahkan kembali, jumlah digabung (True)
# Stok Keyboard berkurang karena transaksi lain
produk1.kurangi_stok(4)
print("Total Pembayaran          :", belanja.get_total())
belanja.tampilkan_rincian()
print("Stok Sebelum Checkout     :", produk1.get_stok(), produk2.get_stok())
print("Status Checkout           :", belanja.checkout()) # Checkout ditolak karena stok Keyboard tidak cukup (False)
proses(PembayaranTunai())
proses(PembayaranQR())



print("\n       CHECKOUT KOSONG" )
belanja = Transaksi("TR003", pelanggan2)
belanja.tampilkan_rincian()
print("Stok Sebelum              :", produk1.get_stok(), produk2.get_stok())
print("Status Checkout           :", belanja.checkout())  # Checkout keranjang kosong (False)
print("Checkout ulang            :", belanja.checkout())


print("\n ---- PANGGIL METHOD tampilkan_info() SEMUA PRODUK ----")
print(produk1.tampilkan_info())
print(produk2.tampilkan_info())
print(produk3.tampilkan_info())
print(produk4.tampilkan_info())
print(produk5.tampilkan_info())
print(produk6.tampilkan_info())
print(produk7.tampilkan_info())

Transaksi.hitung_total_bayar(harga = 7000)
Transaksi.hitung_total_bayar(jumlah = 3)
Transaksi.hitung_total_bayar()
