class India():
    def capital(self):
        print("New Delhi is the capital of India.")
    def language(self):
        print("Hindi is the most-spoken language in India.")
    def development(self):
        print("India is developing their country.")
class USA():
    def capital(self):
        print("Washington D.C is the capital of India.")
    def language(self):
        print("English is the most-spoken language in USA.")
    def development(self):
        print("USA is a developed country.")
India_Obj = India()
USA_Obj = USA()

for country in (India_Obj, USA_Obj):
    country.capital()
    country.language()
    country.development()