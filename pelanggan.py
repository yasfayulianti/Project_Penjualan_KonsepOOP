class Pelanggan:
    def __init__(self, id_pelanggan, nama, no_telepon, email, poin=0):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.no_telepon = no_telepon
        self.__email = ""
        if not self.ubah_email(email):
             raise ValueError("Email awal tidak valid")
        self.__poin = poin
        
    def tampilkan_info(self):
        print("Id Pelanggan              :", self.id_pelanggan)
        print("Nama                      :", self.nama)
        print("No Telepon                :", self.no_telepon)
        print("Email                     :", self.__email)
        print("Poin                      :", self.__poin)

    def get_poin (self):
            return self.__poin
    
    def get_email(self):
            return self.__email
    
    def ubah_telepon(self, telepon_baru):
        if not telepon_baru.isdigit():
            return False
        self.no_telepon = telepon_baru
        return True

    def ubah_email(self, email_baru):
         if "@" not in email_baru or "." not in email_baru:
              return False
         self.__email = email_baru
         return True
         
    def tambah_poin(self, jumlah):
        if jumlah <= 0:
             return False
        self.__poin += jumlah
        return True

    