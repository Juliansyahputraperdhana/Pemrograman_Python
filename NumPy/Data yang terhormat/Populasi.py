import numpy as np
import matplotlib.pyplot as plt

# Data populasi New York (2023 ke 2013) - data yang Anda berikan
ny_population = np.array([19571216, 19673200, 19854526, 20104710, 19463131, 
                         19544098, 19593849, 19636391, 19657321, 19653431, 19626488])

# Data populasi Jakarta (2023 ke 2013) - dari data yang ditemukan
jakarta_population = np.array([11249000, 11075000, 10915000, 10770000, 10639000,
                              10517000, 10401000, 10287000, 10173000, 10061000, 9951000])

# Tahun dari 2023 ke 2013
years = np.array([2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013])

print("=== ANALISIS POPULASI KOTA METROPOLITAN ===")
print()

# Analisis New York
print("🏙️  NEW YORK METROPOLITAN AREA")
print("="*40)
print("📊 Data Populasi (2023-2013):")
for i, (year, pop) in enumerate(zip(years, ny_population)):
    print(f"{year}: {pop:,} jiwa")

print()
print("📈 STATISTIK DASAR:")
print(f"Item pertama (2023): {ny_population[0]:,} jiwa")
print(f"Item terakhir (2013): {ny_population[-1]:,} jiwa")
print(f"Selisih 10 tahun: {ny_population[0] - ny_population[-1]:,} jiwa")

if ny_population[0] > ny_population[-1]:
    print(f"📈 Populasi NAIK {abs(ny_population[0] - ny_population[-1]):,} jiwa dalam 10 tahun")
else:
    print(f"📉 Populasi TURUN {abs(ny_population[0] - ny_population[-1]):,} jiwa dalam 10 tahun")

print()
print("🦠 PERIODE COVID-19 (2020-2022):")
# Slicing untuk tahun 2020-2022 (indeks 3, 2, 1 karena array terbalik)
covid_years = years[1:4]  # 2022, 2021, 2020
covid_pop_ny = ny_population[1:4]  # Data yang sesuai

print("Data New York selama COVID-19:")
for year, pop in zip(covid_years, covid_pop_ny):
    print(f"  {year}: {pop:,} jiwa")

print()
print("="*60)
print()

# Analisis Jakarta
print("🏙️  JAKARTA METROPOLITAN AREA")
print("="*40)
print("📊 Data Populasi (2023-2013):")
for year, pop in zip(years, jakarta_population):
    print(f"{year}: {pop:,} jiwa")

print()
print("📈 STATISTIK DASAR:")
print(f"Item pertama (2023): {jakarta_population[0]:,} jiwa")
print(f"Item terakhir (2013): {jakarta_population[-1]:,} jiwa")
print(f"Selisih 10 tahun: {jakarta_population[0] - jakarta_population[-1]:,} jiwa")

if jakarta_population[0] > jakarta_population[-1]:
    print(f"📈 Populasi NAIK {abs(jakarta_population[0] - jakarta_population[-1]):,} jiwa dalam 10 tahun")
else:
    print(f"📉 Populasi TURUN {abs(jakarta_population[0] - jakarta_population[-1]):,} jiwa dalam 10 tahun")

print()
print("🦠 PERIODE COVID-19 (2020-2022):")
covid_pop_jakarta = jakarta_population[1:4]  # Data yang sesuai

print("Data Jakarta selama COVID-19:")
for year, pop in zip(covid_years, covid_pop_jakarta):
    print(f"  {year}: {pop:,} jiwa")

print()
print("="*60)
print()

# Perbandingan kedua kota
print("🔄 PERBANDINGAN NEW YORK vs JAKARTA")
print("="*40)
print(f"Populasi 2023:")
print(f"  New York: {ny_population[0]:,} jiwa")
print(f"  Jakarta:  {jakarta_population[0]:,} jiwa")
print(f"  Selisih:  {abs(ny_population[0] - jakarta_population[0]):,} jiwa")

print()
print(f"Pertumbuhan 10 tahun:")
ny_growth = ny_population[0] - ny_population[-1]
jakarta_growth = jakarta_population[0] - jakarta_population[-1]
print(f"  New York: {ny_growth:+,} jiwa")
print(f"  Jakarta:  {jakarta_growth:+,} jiwa")

print()
print("💡 ANALISIS COVID-19 IMPACT:")
# Bandingkan 2019 vs 2020 untuk melihat dampak awal COVID
ny_covid_impact = ny_population[3] - ny_population[4]  # 2020 vs 2019
jakarta_covid_impact = jakarta_population[3] - jakarta_population[4]  # 2020 vs 2019

print(f"Perubahan populasi 2019→2020:")
print(f"  New York: {ny_covid_impact:+,} jiwa")
print(f"  Jakarta:  {jakarta_covid_impact:+,} jiwa")

# Visualisasi
plt.figure(figsize=(15, 10))

# Subplot 1: Trend populasi kedua kota
plt.subplot(2, 2, 1)
plt.plot(years, ny_population/1000000, marker='o', linewidth=2, label='New York', color='blue')
plt.plot(years, jakarta_population/1000000, marker='s', linewidth=2, label='Jakarta', color='red')
plt.title('Trend Populasi Metropolitan (2013-2023)')
plt.xlabel('Tahun')
plt.ylabel('Populasi (Juta Jiwa)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.gca().invert_xaxis()  # Balik sumbu X agar 2013 di kiri

# Subplot 2: Fokus periode COVID-19
plt.subplot(2, 2, 2)
covid_years_reversed = np.flip(covid_years)  # Balik urutan untuk visualisasi
covid_ny_reversed = np.flip(covid_pop_ny)
covid_jakarta_reversed = np.flip(covid_pop_jakarta)

plt.plot(covid_years_reversed, covid_ny_reversed/1000000, marker='o', linewidth=3, label='New York', color='blue')
plt.plot(covid_years_reversed, covid_jakarta_reversed/1000000, marker='s', linewidth=3, label='Jakarta', color='red')
plt.title('Populasi Selama COVID-19 (2020-2022)')
plt.xlabel('Tahun')
plt.ylabel('Populasi (Juta Jiwa)')
plt.legend()
plt.grid(True, alpha=0.3)

# Subplot 3: Perbandingan pertumbuhan
plt.subplot(2, 2, 3)
cities = ['New York', 'Jakarta']
growth_rates = [ny_growth/1000000, jakarta_growth/1000000]
colors = ['blue', 'red']

bars = plt.bar(cities, growth_rates, color=colors, alpha=0.7, edgecolor='black')
plt.title('Pertumbuhan Populasi 10 Tahun (2013-2023)')
plt.ylabel('Pertumbuhan (Juta Jiwa)')
plt.grid(True, alpha=0.3, axis='y')

# Tambahkan label nilai di atas bar
for bar, value in zip(bars, growth_rates):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
             f'{value:+.1f}M', ha='center', va='bottom', fontweight='bold')

# Subplot 4: Dampak COVID tahun pertama
plt.subplot(2, 2, 4)
covid_impact = [ny_covid_impact/1000000, jakarta_covid_impact/1000000]
colors = ['lightblue' if x >= 0 else 'lightcoral' for x in covid_impact]

bars = plt.bar(cities, covid_impact, color=colors, alpha=0.7, edgecolor='black')
plt.title('Dampak COVID-19 (Perubahan 2019→2020)')
plt.ylabel('Perubahan Populasi (Juta Jiwa)')
plt.grid(True, alpha=0.3, axis='y')
plt.axhline(y=0, color='black', linestyle='-', alpha=0.3)

# Tambahkan label nilai di atas bar
for bar, value in zip(bars, covid_impact):
    plt.text(bar.get_x() + bar.get_width()/2, 
             bar.get_height() + (0.01 if value >= 0 else -0.03), 
             f'{value:+.2f}M', ha='center', 
             va='bottom' if value >= 0 else 'top', fontweight='bold')

plt.tight_layout()
plt.show()

# Array manipulation examples
print()
print("🔧 CONTOH OPERASI ARRAY:")
print("="*40)
print("Array awal New York:")
print(f"Bentuk: {ny_population.shape}")
print(f"Tipe data: {ny_population.dtype}")
print()
print("Slicing examples:")
print(f"3 tahun pertama: {ny_population[:3]}")
print(f"3 tahun terakhir: {ny_population[-3:]}")
print(f"Setiap 2 tahun: {ny_population[::2]}")
print()
print("Statistical operations:")
print(f"Rata-rata: {np.mean(ny_population):,.0f} jiwa")
print(f"Median: {np.median(ny_population):,.0f} jiwa")
print(f"Std deviation: {np.std(ny_population):,.0f} jiwa")