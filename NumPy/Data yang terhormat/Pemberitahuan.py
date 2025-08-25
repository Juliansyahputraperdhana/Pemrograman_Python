import numpy as np
import matplotlib.pyplot as plt

# Contoh data notifikasi harian selama seminggu (Anda bisa ganti dengan data asli)
# Format: [Senin, Selasa, Rabu, Kamis, Jumat, Sabtu, Minggu]
notifikasi_harian = np.array([245, 189, 267, 198, 223, 301, 278])

# Nama hari untuk visualisasi
hari = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

print("=== ANALISIS NOTIFIKASI SMARTPHONE ===")
print()

# Statistik dasar
print("📊 STATISTIK DASAR:")
print(f"Total notifikasi seminggu: {np.sum(notifikasi_harian)} notifikasi")
print(f"Rata-rata per hari: {np.mean(notifikasi_harian):.1f} notifikasi")
print(f"Median: {np.median(notifikasi_harian):.1f} notifikasi")
print(f"Standar deviasi: {np.std(notifikasi_harian):.1f}")
print()

# Hari dengan notifikasi tertinggi dan terendah
hari_tertinggi = np.argmax(notifikasi_harian)
hari_terendah = np.argmin(notifikasi_harian)

print("📈 ANALISIS PUNCAK DAN LEMBAH:")
print(f"Hari tersibuk: {hari[hari_tertinggi]} ({notifikasi_harian[hari_tertinggi]} notifikasi)")
print(f"Hari tertenang: {hari[hari_terendah]} ({notifikasi_harian[hari_terendah]} notifikasi)")
print(f"Selisih: {notifikasi_harian[hari_tertinggi] - notifikasi_harian[hari_terendah]} notifikasi")
print()

# Perbandingan dengan rata-rata penelitian (237 notifikasi/hari)
rata_rata_penelitian = 237
print("🔍 PERBANDINGAN DENGAN PENELITIAN:")
print(f"Rata-rata penelitian: {rata_rata_penelitian} notifikasi/hari")
print(f"Rata-rata Anda: {np.mean(notifikasi_harian):.1f} notifikasi/hari")

if np.mean(notifikasi_harian) > rata_rata_penelitian:
    print(f"Anda menerima {np.mean(notifikasi_harian) - rata_rata_penelitian:.1f} notifikasi lebih banyak dari rata-rata!")
else:
    print(f"Anda menerima {rata_rata_penelitian - np.mean(notifikasi_harian):.1f} notifikasi lebih sedikit dari rata-rata!")
print()

# Analisis pola weekend vs weekdays
weekdays = notifikasi_harian[:5]  # Senin-Jumat
weekend = notifikasi_harian[5:]   # Sabtu-Minggu

print("📅 POLA WEEKDAY VS WEEKEND:")
print(f"Rata-rata weekday: {np.mean(weekdays):.1f} notifikasi")
print(f"Rata-rata weekend: {np.mean(weekend):.1f} notifikasi")
print()

# Menampilkan data harian
print("📋 DATA HARIAN:")
for i, (h, n) in enumerate(zip(hari, notifikasi_harian)):
    status = "📈" if n > np.mean(notifikasi_harian) else "📉"
    print(f"{h}: {n} notifikasi {status}")
print()

# Membuat visualisasi
plt.figure(figsize=(12, 8))

# Subplot 1: Bar chart harian
plt.subplot(2, 2, 1)
colors = ['lightcoral' if n > np.mean(notifikasi_harian) else 'lightblue' for n in notifikasi_harian]
plt.bar(hari, notifikasi_harian, color=colors, edgecolor='black', alpha=0.7)
plt.axhline(y=np.mean(notifikasi_harian), color='red', linestyle='--', label=f'Rata-rata: {np.mean(notifikasi_harian):.1f}')
plt.axhline(y=rata_rata_penelitian, color='orange', linestyle='--', label=f'Rata-rata penelitian: {rata_rata_penelitian}')
plt.title('Notifikasi Harian')
plt.ylabel('Jumlah Notifikasi')
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, alpha=0.3)

# Subplot 2: Line plot trend
plt.subplot(2, 2, 2)
plt.plot(hari, notifikasi_harian, marker='o', linewidth=2, markersize=8, color='purple')
plt.title('Trend Notifikasi Mingguan')
plt.ylabel('Jumlah Notifikasi')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

# Subplot 3: Pie chart weekday vs weekend
plt.subplot(2, 2, 3)
labels = ['Weekday', 'Weekend']
sizes = [np.sum(weekdays), np.sum(weekend)]
colors = ['skyblue', 'lightgreen']
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
plt.title('Distribusi Weekday vs Weekend')

# Subplot 4: Histogram
plt.subplot(2, 2, 4)
plt.hist(notifikasi_harian, bins=5, color='gold', alpha=0.7, edgecolor='black')
plt.axvline(np.mean(notifikasi_harian), color='red', linestyle='--', label=f'Mean: {np.mean(notifikasi_harian):.1f}')
plt.title('Distribusi Notifikasi')
plt.xlabel('Jumlah Notifikasi')
plt.ylabel('Frekuensi')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Tips berdasarkan analisis
print("💡 REKOMENDASI:")
if np.mean(notifikasi_harian) > rata_rata_penelitian:
    print("- Pertimbangkan untuk mengurangi notifikasi yang tidak penting")
    print("- Gunakan mode 'Do Not Disturb' pada jam-jam tertentu")
    print("- Review aplikasi yang memberikan notifikasi terbanyak")

if np.std(notifikasi_harian) > 50:
    print("- Pola notifikasi Anda cukup bervariasi antar hari")
    print("- Coba identifikasi aktivitas yang menyebabkan lonjakan notifikasi")

if np.mean(weekend) > np.mean(weekdays):
    print("- Notifikasi weekend lebih tinggi - pertimbangkan digital detox")
else:
    print("- Bagus! Weekend Anda lebih tenang dari weekday")