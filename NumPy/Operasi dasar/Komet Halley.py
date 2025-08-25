import numpy as np

print("🌟 KOMET HALLEY - JADWAL KEMUNCULAN 🌟")
print("=" * 45)

# Informasi dasar tentang Komet Halley
print("INFORMASI KOMET HALLEY:")
print("- Periode orbit: 75 tahun")
print("- Kemunculan terakhir: 1986")
print("- Kemunculan berikutnya: 2061")
print("- Satu-satunya komet berperiode pendek yang terlihat mata telanjang")
print()

# Menggunakan np.arange() untuk membuat deret tahun kemunculan
# Mulai dari 1986, dengan step 75 tahun, sampai tahun 3000
halley_years = np.arange(1986, 3001, 75)

print("TAHUN-TAHUN KEMUNCULAN KOMET HALLEY (1986-3000):")
print("Menggunakan np.arange(1986, 3001, 75)")
print("-" * 50)

# Tampilkan semua tahun kemunculan
for i, year in enumerate(halley_years, 1):
    if year == 1986:
        status = "(Kemunculan terakhir)"
    elif year == 2061:
        status = "(Kemunculan berikutnya)"
    else:
        status = ""
    
    print(f"{i:2d}. Tahun {year} {status}")

print()

# Analisis data
print("ANALISIS DATA:")
print("-" * 20)
print(f"Total kemunculan: {len(halley_years)} kali")
print(f"Rentang waktu: {halley_years[-1] - halley_years[0]} tahun")
print(f"Tahun pertama: {halley_years[0]}")
print(f"Tahun terakhir: {halley_years[-1]}")

# Kemunculan dalam abad ini dan berikutnya
current_century = halley_years[(halley_years >= 2000) & (halley_years < 2100)]
next_century = halley_years[(halley_years >= 2100) & (halley_years < 2200)]

print(f"\nKemunculan di abad 21 (2000-2099): {len(current_century)} kali")
if len(current_century) > 0:
    print(f"  Tahun: {current_century}")

print(f"Kemunculan di abad 22 (2100-2199): {len(next_century)} kali")
if len(next_century) > 0:
    print(f"  Tahun: {next_century}")

# Berapa lama lagi sampai kemunculan berikutnya?
current_year = 2024
next_appearance = 2061
years_to_wait = next_appearance - current_year

print(f"\nINFO MENARIK:")
print("-" * 15)
print(f"Tahun sekarang: {current_year}")
print(f"Kemunculan berikutnya: {next_appearance}")
print(f"Waktu tunggu: {years_to_wait} tahun lagi")

# Generasi yang akan melihat
print(f"\nJika Anda berusia 20 tahun sekarang:")
print(f"- Anda akan berusia {20 + years_to_wait} tahun saat Komet Halley muncul")
print(f"- Kemunculan setelahnya (2136): Anda akan berusia {20 + years_to_wait + 75} tahun")

# Array info
print(f"\nINFO ARRAY:")
print("-" * 12)
print(f"Bentuk array: {halley_years.shape}")
print(f"Tipe data: {halley_years.dtype}")
print(f"Array: {halley_years}")