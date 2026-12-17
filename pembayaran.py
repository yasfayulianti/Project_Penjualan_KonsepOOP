class PembayaranTunai:
  def bayar(self):
    return "Bayar tunai"

class PembayaranQR:
  def bayar(self):
    return "Bayar QR"

def proses(pembayaran):
  print(pembayaran.bayar())
  
proses(PembayaranTunai())
proses(PembayaranQR())
