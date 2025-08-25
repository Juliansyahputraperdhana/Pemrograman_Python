# Input pH level dari user
ph = float(input("Masukkan nilai pH (0 - 14): "))

# Deteksi jenis larutan berdasarkan pH
if ph < 7:
    print("Larutan bersifat ASAM 🧪")
elif ph == 7:
    print("Larutan bersifat NETRAL 💧")
elif ph > 7 and ph <= 14:
    print("Larutan bersifat BASA 🧼")
else:
    print("Nilai pH tidak valid ❌")
