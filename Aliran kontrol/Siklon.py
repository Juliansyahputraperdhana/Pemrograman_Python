# the_cyclone.py

# Meminta input tinggi badan dari pengguna dan mengonversinya ke integer
height = int(input('What is your height (cm)? '))

# Meminta input jumlah kredit dari pengguna dan mengonversinya ke integer
credits = int(input('How many credits do you have? '))

# Menentukan kelayakan berdasarkan tinggi badan dan kredit
if height >= 137 and credits >= 10:
    print('Nikmati perjalanannya!')
elif credits >= 10 and height < 137:
    print('Kamu tidak cukup tinggi untuk naik.')
elif height >= 137 and credits < 10:
    print('Anda tidak memiliki cukup kredit.')
else:
    print('Maaf, Anda belum memenuhi salah satu persyaratan.')