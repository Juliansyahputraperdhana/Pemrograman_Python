import numpy as np

# Data waktu coding harian selama 4 minggu (dalam menit)
month_results = np.array([56, 100, 33, 0, 45, 45, 46, 34, 89, 180, 60, 45, 45, 44, 46, 45, 0, 0, 15, 90, 301, 197, 20, 60, 45, 45, 42, 45])

print("#30NITES OF CODE - ANALISIS DATA BULANAN")
print("=" * 45)

# PREDIKSI BENTUK ARRAY (tanpa mengetik kode)
print("PREDIKSI BENTUK ARRAY:")
print("- Array berisi data harian selama 4 minggu")
print("- 4 minggu × 7 hari = 28 hari")
print("- Jadi bentuk array seharusnya: (28,)")
print()

# KONFIRMASI dengan .shape
print("KONFIRMASI MENGGUNAKAN .shape:")
print(f"Bentuk array sebenarnya: {month_results.shape}")
print(f"Jumlah elemen: {month_results.size}")
print()

# TAMPILKAN DATA ASLI
print("DATA ASLI (1 dimensi):")
print(month_results)
print()

# RESHAPE menjadi format mingguan (4 minggu × 7 hari)
print("RESHAPE MENJADI FORMAT MINGGUAN:")
weekly_data = month_results.reshape(4, 7)
print("Bentuk array setelah reshape:", weekly_data.shape)
print()

# TAMPILKAN DATA MINGGUAN
days = ['Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min']
print("DATA MINGGUAN (dalam menit):")
print("-" * 50)
print(f"{'Minggu':<8}", end="")
for day in days:
    print(f"{day:>6}", end="")
print()
print("-" * 50)

for week_num, week_data in enumerate(weekly_data, 1):
    print(f"Minggu {week_num:<2}", end="")
    for day_time in week_data:
        print(f"{day_time:>6}", end="")
    print()

print()

# ANALISIS PER MINGGU
print("ANALISIS PER MINGGU:")
print("-" * 30)
for week_num, week_data in enumerate(weekly_data, 1):
    total_week = week_data.sum()
    avg_week = week_data.mean()
    days_coded = np.count_nonzero(week_data)
    print(f"Minggu {week_num}:")
    print(f"  Total: {total_week} menit ({total_week/60:.1f} jam)")
    print(f"  Rata-rata: {avg_week:.1f} menit/hari")
    print(f"  Hari coding: {days_coded}/7 hari")
    print()

# STATISTIK KESELURUHAN
print("STATISTIK KESELURUHAN:")
print("-" * 25)
total_time = month_results.sum()
avg_daily = month_results.mean()
days_coded_total = np.count_nonzero(month_results)
max_day = month_results.max()
min_day = month_results.min()

print(f"Total waktu coding: {total_time} menit ({total_time/60:.1f} jam)")
print(f"Rata-rata harian: {avg_daily:.1f} menit")
print(f"Hari coding: {days_coded_total}/28 hari")
print(f"Hari terlama: {max_day} menit")
print(f"Hari terpendek: {min_day} menit (tidak coding)")