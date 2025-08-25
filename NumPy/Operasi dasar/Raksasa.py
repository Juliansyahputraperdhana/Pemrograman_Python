import numpy as np

# Data penumpang Titanic (50 penumpang)
# Kolom: [ID, Survived, Class, Age]
passengers = np.array([
    [1, 0, 3, 22],    [2, 1, 1, 38],    [3, 1, 3, 26],    [4, 1, 1, 35],    [5, 0, 3, 35],
    [6, 0, 3, 18],    [7, 0, 1, 54],    [8, 0, 3, 2],     [9, 1, 3, 27],   [10, 1, 2, 14],
   [11, 1, 3, 4],    [12, 1, 1, 58],   [13, 0, 3, 20],   [14, 0, 3, 39],   [15, 0, 3, 14],
   [16, 1, 2, 55],   [17, 0, 3, 2],    [18, 1, 2, 12],   [19, 0, 3, 31],   [20, 1, 3, 8],
   [21, 0, 2, 35],   [22, 1, 2, 34],   [23, 1, 3, 15],   [24, 1, 1, 28],   [25, 0, 3, 8],
   [26, 1, 3, 38],   [27, 0, 3, 2],    [28, 0, 1, 1],    [29, 1, 3, 5],    [30, 0, 3, 18],
   [31, 0, 1, 40],   [32, 1, 1, 70],   [33, 1, 3, 33],   [34, 0, 2, 66],   [35, 0, 1, 28],
   [36, 0, 1, 42],   [37, 1, 3, 5],    [38, 0, 3, 18],   [39, 0, 3, 18],   [40, 1, 3, 14],
   [41, 0, 3, 40],   [42, 0, 2, 27],   [43, 0, 3, 29],   [44, 1, 2, 0],    [45, 1, 3, 19],
   [46, 0, 3, 33],   [47, 0, 3, 14],   [48, 1, 3, 22],   [49, 0, 3, 41],   [50, 0, 3, 18]
])

print("🚢 ANALISIS DATA PENUMPANG TITANIC 🚢")
print("=" * 50)

# 1. BENTUK ARRAY
print("1. BENTUK ARRAY:")
print(f"   Shape: {passengers.shape}")
print(f"   Artinya: {passengers.shape[0]} penumpang, {passengers.shape[1]} kolom data")
print()

# Ekstrak kolom untuk analisis
passenger_ids = passengers[:, 0]
survived = passengers[:, 1]
passenger_class = passengers[:, 2]
ages = passengers[:, 3]

# 2. USIA RATA-RATA
print("2. USIA RATA-RATA PENUMPANG:")
average_age = ages.mean()
print(f"   Usia rata-rata: {average_age:.1f} tahun")
print()

# 3. PENUMPANG TERTUA DAN TERMUDA
print("3. PENUMPANG TERTUA DAN TERMUDA:")
oldest_age = ages.max()
youngest_age = ages.min()
oldest_passenger_id = passenger_ids[ages == oldest_age][0]
youngest_passenger_id = passenger_ids[ages == youngest_age][0]

print(f"   Penumpang tertua: ID #{oldest_passenger_id}, usia {oldest_age} tahun")
print(f"   Penumpang termuda: ID #{youngest_passenger_id}, usia {youngest_age} tahun")
print()

# 4. PERSENTASE YANG SELAMAT
print("4. TINGKAT KESELAMATAN KESELURUHAN:")
total_passengers = len(passengers)
survivors = np.sum(survived)
survival_rate = (survivors / total_passengers) * 100

print(f"   Total penumpang: {total_passengers}")
print(f"   Yang selamat: {survivors}")
print(f"   Yang tidak selamat: {total_passengers - survivors}")
print(f"   Tingkat keselamatan: {survival_rate:.1f}%")
print()

# 5. PERSENTASE YANG SELAMAT BERDASARKAN KELAS
print("5. TINGKAT KESELAMATAN BERDASARKAN KELAS PENUMPANG:")
print("-" * 55)

class_names = {1: "Kelas Atas (1st Class)", 2: "Kelas Menengah (2nd Class)", 3: "Kelas Bawah (3rd Class)"}

for class_num in [1, 2, 3]:
    # Filter penumpang berdasarkan kelas
    class_mask = passenger_class == class_num
    class_passengers = passengers[class_mask]
    
    total_in_class = len(class_passengers)
    survived_in_class = np.sum(class_passengers[:, 1])  # kolom survived
    survival_rate_class = (survived_in_class / total_in_class) * 100 if total_in_class > 0 else 0
    
    print(f"   {class_names[class_num]}:")
    print(f"     Total penumpang: {total_in_class}")
    print(f"     Yang selamat: {survived_in_class}")
    print(f"     Tingkat keselamatan: {survival_rate_class:.1f}%")
    print()

# STATISTIK TAMBAHAN
print("📊 STATISTIK TAMBAHAN:")
print("-" * 25)

# Distribusi usia
print(f"Usia termuda: {youngest_age} tahun")
print(f"Usia tertua: {oldest_age} tahun")
print(f"Median usia: {np.median(ages):.1f} tahun")
print(f"Standar deviasi usia: {np.std(ages):.1f} tahun")
print()

# Distribusi kelas
print("Distribusi penumpang per kelas:")
for class_num in [1, 2, 3]:
    count = np.sum(passenger_class == class_num)
    percentage = (count / total_passengers) * 100
    print(f"  {class_names[class_num]}: {count} orang ({percentage:.1f}%)")

print()

# TEMUAN MENARIK
print("🔍 TEMUAN MENARIK:")
print("-" * 20)

# Anak-anak (usia < 18)
children_mask = ages < 18
children_count = np.sum(children_mask)
children_survived = np.sum(survived[children_mask])
children_survival_rate = (children_survived / children_count) * 100 if children_count > 0 else 0

print(f"Anak-anak (< 18 tahun): {children_count} orang")
print(f"Anak-anak yang selamat: {children_survived} ({children_survival_rate:.1f}%)")
print()

# Dewasa (usia >= 18)
adults_mask = ages >= 18
adults_count = np.sum(adults_mask)
adults_survived = np.sum(survived[adults_mask])
adults_survival_rate = (adults_survived / adults_count) * 100 if adults_count > 0 else 0

print(f"Dewasa (≥ 18 tahun): {adults_count} orang")
print(f"Dewasa yang selamat: {adults_survived} ({adults_survival_rate:.1f}%)")

print()
print("🐦 SIAP UNTUK DIBAGIKAN DI TWITTER! 🐦")
print("=" * 40)
print("📊 Analisis Data Titanic (50 penumpang):")
print(f"• Tingkat keselamatan: {survival_rate:.1f}%")
print(f"• Usia rata-rata: {average_age:.1f} tahun")
print("• Keselamatan per kelas:")
for class_num in [1, 2, 3]:
    class_mask = passenger_class == class_num
    class_passengers = passengers[class_mask]
    total_in_class = len(class_passengers)
    survived_in_class = np.sum(class_passengers[:, 1])
    survival_rate_class = (survived_in_class / total_in_class) * 100 if total_in_class > 0 else 0
    print(f"  - Kelas {class_num}: {survival_rate_class:.1f}%")
print("#DataScience #Titanic #NumPy")