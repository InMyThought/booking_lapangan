from django.db import models

# Tabel 1: JenisLapangan (Mirip dengan model Role)
# Contoh: Futsal, Badminton, Basket
class JenisLapangan(models.Model):
    nama = models.CharField(max_length=50) 
    deskripsi = models.TextField()

    def __str__(self):
        return self.nama

# Tabel 2: Lapangan (Mirip dengan model Hero)
# Berelasi ke JenisLapangan
class Lapangan(models.Model):
    jenis = models.ForeignKey(JenisLapangan, on_delete=models.CASCADE, related_name='lapangan_list')
    nama = models.CharField(max_length=100) # Misal: Lapangan A (Vinyl)
    keterangan = models.TextField(verbose_name="Keterangan Fasilitas")
    harga_per_jam = models.IntegerField(verbose_name="Harga per Jam (Rp)")

    def __str__(self):
        return f"{self.nama} ({self.jenis.nama})"

# Tabel 3: Booking (Mirip dengan model Skill)
# Berelasi ke Lapangan
class Booking(models.Model):
    lapangan = models.ForeignKey(Lapangan, on_delete=models.CASCADE, related_name='booking_list')
    nama_pemesan = models.CharField(max_length=100)
    waktu_mulai = models.DateTimeField()
    waktu_selesai = models.DateTimeField()
    catatan = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Booking {self.lapangan.nama} oleh {self.nama_pemesan}"