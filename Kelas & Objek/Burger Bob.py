# bobs_burgers.py

class Restaurant:
    def __init__(self, name, cuisine_type, rating, is_open):
        self.name = name
        self.cuisine_type = cuisine_type
        self.rating = rating
        self.is_open = is_open

# Membuat instance Bob's Burgers
bobs_burgers = Restaurant("Bob's Burgers", "American Diner", 4.7, False)

# Dua restoran favorit lainnya
sate_khas_madura = Restaurant("Sate Khas Madura", "Indonesian Satay", 4.5, True)
rawon_setan = Restaurant("Rawon Setan", "East Javanese Cuisine", 4.8, True)

# Menampilkan atribut masing-masing restoran
print(vars(bobs_burgers))
print(vars(sate_khas_madura))
print(vars(rawon_setan))