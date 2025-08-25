import wikipedia

# Ubah bahasa jika ingin (opsional)
# wikipedia.set_lang("id")  # Bahasa Indonesia
# wikipedia.set_lang("en")  # Bahasa Inggris (default)

# Cari topik
search_term = "Python (bahasa pemrograman)"

# Ambil ringkasan
try:
    summary = wikipedia.summary(search_term, sentences=2)
    print(f"Ringkasan untuk '{search_term}':\n")
    print(summary)
except wikipedia.exceptions.DisambiguationError as e:
    print(f"Topik '{search_term}' ambigu. Pilih salah satu dari: {e.options}")
except wikipedia.exceptions.PageError:
    print(f"Halaman untuk '{search_term}' tidak ditemukan.")