# 99_bottles.py

# Loop dari 99 sampai 1 (inklusif)
# range(start, stop, step)
# start = 99 (jumlah botol awal)
# stop = 0 (loop akan berhenti sebelum 0, yaitu sampai 1)
# step = -1 (menghitung mundur)
for bottles in range(99, 0, -1):
    # Baris 1: {jumlah} botol bir di dinding
    print(f"{bottles} botol bir di dinding")
    # Baris 2: {jumlah} botol bir
    print(f"{bottles} botol bir")
    # Baris 3: Ambil satu, edarkan ke sekeliling
    print("Ambil satu, edarkan ke sekeliling")
    # Baris 4: {jumlah - 1} botol bir di dinding
    # Kita perlu menangani kasus terakhir saat sisa botol adalah 0
    if bottles - 1 == 0:
        print("Tidak ada lagi botol bir di dinding!")
    else:
        print(f"{bottles - 1} botol bir di dinding")
    print() # Cetak baris kosong untuk pemisah antar bait