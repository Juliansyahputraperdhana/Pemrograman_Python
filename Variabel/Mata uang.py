# --- The Legend of Python: Chapter 1 - Currency Conversion ---

print("Welcome to the first chapter of The Legend of Python! 🐍")
print("The programming language we are learning is called Python, created by a developer named Guido van Rossum in the early 90s.")
print("-" * 50) # Garis pemisah untuk keterbacaan

# --- Data Input ---
pesos = 5600
soles = 105
reais = 280
usd_given = 413.0 # Angka 413.0 yang Anda sebutkan, diasumsikan dalam USD

# --- Nilai Tukar (Asumsi - per 24 Juli 2025) ---
# Penting: Nilai tukar ini adalah perkiraan dan bisa berubah sewaktu-waktu.
# Untuk hasil yang akurat, selalu gunakan nilai tukar terbaru dari sumber terpercaya.
usd_per_php = 0.017  # 1 Peso Filipina = 0.017 USD
usd_per_pen = 0.26   # 1 Sol Peru = 0.26 USD
usd_per_brl = 0.18   # 1 Real Brasil = 0.18 USD

# --- Perhitungan Konversi ---
usd_from_pesos = pesos * usd_per_php
usd_from_soles = soles * usd_per_pen
usd_from_reais = reais * usd_per_brl

# --- Total Uang dalam USD ---
total_usd = usd_from_pesos + usd_from_soles + usd_from_reais + usd_given

# --- Output Hasil ---
print(f"Jumlah Peso yang Anda miliki: {pesos} Peso")
print(f"Jumlah Sol yang Anda miliki: {soles} Sol")
print(f"Jumlah Real yang Anda miliki: {reais} Real")
print(f"Jumlah Dolar yang sudah Anda miliki: {usd_given} USD")
print("-" * 50)

print(f"Konversi: {pesos} PHP = {usd_from_pesos:.2f} USD")
print(f"Konversi: {soles} PEN = {usd_from_soles:.2f} USD")
print(f"Konversi: {reais} BRL = {usd_from_reais:.2f} USD")
print("-" * 50)