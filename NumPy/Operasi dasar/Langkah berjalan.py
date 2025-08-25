import numpy as np

# Contoh data langkah dalam seminggu (7 hari)
# Anda bisa mengganti nilai-nilai ini dengan data langkah sebenarnya dari ponsel Anda
weekly_steps = np.array([8542, 12350, 6789, 10245, 9876, 15432, 7234])

# Label hari untuk memudahkan pemahaman
days = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

print("ANALISIS LANGKAH MINGGUAN")
print("=" * 30)

print("\nData langkah per hari:")
for day, steps in zip(days, weekly_steps):
    print(f"{day:<8}: {steps:,} langkah")

print(f"\nArray langkah: {weekly_steps}")

print("\nANALISIS STATISTIK:")
print("-" * 20)

# Menggunakan fungsi NumPy untuk analisis
minimum_steps = weekly_steps.min()
maximum_steps = weekly_steps.max()
total_steps = weekly_steps.sum()
average_steps = weekly_steps.mean()  # Note: NumPy uses .mean() instead of .average()

print(f"Minimum langkah: {minimum_steps:,} langkah")
print(f"Maksimum langkah: {maximum_steps:,} langkah")
print(f"Total langkah:   {total_steps:,} langkah")
print(f"Rata-rata:       {average_steps:,.1f} langkah per hari")

# Informasi tambahan
print(f"\nINFORMASI TAMBAHAN:")
print("-" * 20)
print(f"Hari dengan langkah minimum: {days[np.argmin(weekly_steps)]}")
print(f"Hari dengan langkah maksimum: {days[np.argmax(weekly_steps)]}")
print(f"Standar deviasi: {np.std(weekly_steps):,.1f}")

# Target langkah harian (biasanya 10,000 langkah)
target_daily = 10000
days_reached_target = np.sum(weekly_steps >= target_daily)
print(f"Hari mencapai target {target_daily:,} langkah: {days_reached_target} dari 7 hari")