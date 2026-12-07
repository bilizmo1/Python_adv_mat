#intro for today 


#int string float bool None

x = 10
#type() - typ zmiennej 

type(x)

print(type(x))

# aby uzytkwonik podal zmienna - input()

#a = int(input()) # domsylnie wszystko jest stringiem

# napisz mi program, ktróy pobiera od uzykownika 


# a % 10 - reszta z dzielenia przez 10 (modulo)
# a // 10 -- dzielenie całkowitoliczbowe 

#if a % 2 == 0:
    #print("parzyste")
#else:
    #
    # 
    #print("nieparzyste")

# ' ' - char "" - string
suma = 0

for i in range(21):
    suma = suma + i


def suma(x,y):
    return x + y

# typy złozone: tablice, krotki/zbiory, słowniki(dict)

A = [1,2,3,4,5]

#print(A[1])

# wypisac po indeksach 
#for i in range(len(A)):
    #print(A[i])
    

#wypisanie po wartosciach

suma_tab=0
for a in A:
    suma_tab+=a

    

# Set - zbiór, nieuporządkowany elementów UNIKATOWYCH


zapisane_maile = [
    "jan@firma.pl",
    "anna@gmail.com",
    "jan@firma.pl",      # duplikat
    "piotr@wp.pl",
    "anna@gmail.com"     # duplikat
]



unikalne_maile = set(zapisane_maile)

print(unikalne_maile)


newsletter_ogolny = {"jan@firma.pl", "anna@gmail.com", "piotr@wp.pl"}
klienci_vip = {"anna@gmail.com", "kasia@onet.pl", "marek@interia.pl"}


wspolni_klienci = newsletter_ogolny & klienci_vip

wszyscy = newsletter_ogolny | klienci_vip

# słownik - dictionary -- przechowuje informacje w postaci key: value 

uczen = {
    "imie": "Marek",
    "wiek": 18,
    "przedmiot": "informatyka",
    "oceny": [5, 4, 5]
}

print(uczen["imie"])

#dodaj miasto - warszawa 

uczen["miasto"] = "warszawa"

print(uczen)





















