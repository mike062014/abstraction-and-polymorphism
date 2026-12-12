class Ghana():
    def capital(self):
        print("Accra is the capital of Ghana")

    def language(self):
        print("Twi is the main language of Ghana")

    def type(self):
        print("Ghana is a devloping country")

class USA():
    def capital(self):
        print("\nWashighton D.C is the capital of USA")

    def language(self):
        print("English is the main language of USA")

    def type(self):
        print("USA is a developed country") 
obj_gha = Ghana()
obj_usa = USA()

for country in (obj_gha, obj_usa):
    country.capital()
    country.language()
    country.type()