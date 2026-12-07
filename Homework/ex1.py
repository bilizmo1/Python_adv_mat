
# ZAKRES MATERIAŁU:
# - Typy danych: int, float, str, bool, None
# - Funkcje print(), input(), type()
# - Konwersja typów danych
# - Operatory arytmetyczne
# - Modulo (%) i dzielenie całkowitoliczbowe (//)
# - Instrukcje warunkowe if / elif / else
# - Pętla for i funkcja range()
# - Funkcje i instrukcja return
# - Listy (list)
# - Zbiory (set)
# - Słowniki (dict)
#
# INSTRUKCJA:
# 1. Przeczytaj dokładnie polecenie.
# 2. Napisz rozwiązanie pod treścią zadania.
# 3. Uruchom program i sprawdź poprawność wyniku.
# 4. Przetestuj program dla różnych danych wejściowych.
# =========================================================


# =========================================================
# ZADANIE 1 - TYPY DANYCH
# =========================================================

# Utwórz pięć zmiennych:
# - wiek: liczba całkowita
# - wzrost: liczba zmiennoprzecinkowa
# - imie: napis
# - czy_student: wartość logiczna
# - numer_telefonu: brak wartości (None)
#
# Następnie wypisz wartość oraz typ każdej zmiennej.
#
# Wykorzystaj funkcję type().





# =========================================================
# ZADANIE 2 - DANE UŻYTKOWNIKA
# =========================================================

# Napisz program, który pobiera od użytkownika:
# - imię,
# - wiek,
# - wzrost w metrach.
#
# Zastosuj odpowiednie typy danych.
#
# Następnie wypisz wszystkie informacje oraz oblicz,
# ile lat użytkownik będzie miał za 10 lat.
#
# Przykład:
# Imię: Marek
# Wiek: 18
# Wzrost: 1.82
#
# Wynik:
# Marek ma 18 lat i 1.82 m wzrostu.
# Za 10 lat będzie miał 28 lat.





# =========================================================
# ZADANIE 3 - PROSTY KALKULATOR
# =========================================================

# Pobierz od użytkownika dwie liczby całkowite.
# Zakładamy, że druga liczba jest różna od zera.
#
# Oblicz i wypisz:
# - sumę,
# - różnicę,
# - iloczyn,
# - iloraz,
# - wynik dzielenia całkowitoliczbowego,
# - resztę z dzielenia.
#
# Przykład:
# a = 17
# b = 5
#
# Suma: 22
# Różnica: 12
# Iloczyn: 85
# Iloraz: 3.4
# Dzielenie całkowitoliczbowe: 3
# Reszta z dzielenia: 2





# =========================================================
# ZADANIE 4 - ROZKŁAD LICZBY NA CYFRY
# =========================================================

# Pobierz od użytkownika dodatnią liczbę trzycyfrową.
#
# Za pomocą operatorów % oraz // wyznacz:
# - cyfrę jedności,
# - cyfrę dziesiątek,
# - cyfrę setek.
#
# Następnie oblicz sumę wszystkich cyfr.
#
# Przykład:
# Liczba: 583
#
# Jedności: 3
# Dziesiątki: 8
# Setki: 5
# Suma cyfr: 16
#
# Nie zamieniaj liczby na napis (str).





# =========================================================
# ZADANIE 5 - PODZIELNOŚĆ LICZBY
# =========================================================

# Pobierz od użytkownika liczbę całkowitą.
#
# Sprawdź:
# 1. Czy liczba jest parzysta, czy nieparzysta.
# 2. Czy liczba jest podzielna przez 3.
# 3. Czy liczba jest podzielna przez 5.
#
# Przykład:
# Liczba: 15
#
# Liczba jest nieparzysta.
# Liczba jest podzielna przez 3.
# Liczba jest podzielna przez 5.





# =========================================================
# ZADANIE 6 - SYSTEM RABATOWY
# =========================================================

# Pobierz od użytkownika wartość zakupów.
# Zakładamy, że wartość zakupów jest nieujemna.
#
# Zastosuj odpowiedni rabat:
# - poniżej 100 zł: brak rabatu,
# - od 100 zł do poniżej 300 zł: rabat 5%,
# - od 300 zł do poniżej 500 zł: rabat 10%,
# - od 500 zł: rabat 15%.
#
# Wypisz:
# - początkową wartość zakupów,
# - wysokość rabatu w złotówkach,
# - końcową kwotę do zapłaty.
#
# Przykład:
# Wartość zakupów: 400 zł
# Rabat: 40 zł
# Do zapłaty: 360 zł





# =========================================================
# ZADANIE 7 - SUMA LICZB PARZYSTYCH
# =========================================================

# Pobierz od użytkownika dodatnią liczbę całkowitą n.
#
# Za pomocą pętli for:
# 1. Wypisz wszystkie liczby parzyste od 1 do n.
# 2. Oblicz ich sumę.
# 3. Policz, ile jest takich liczb.
#
# Przykład:
# n = 10
#
# Liczby: 2, 4, 6, 8, 10
# Suma: 30
# Liczba elementów: 5





# =========================================================
# ZADANIE 8 - SUMA KWADRATÓW
# =========================================================

# Pobierz od użytkownika dodatnią liczbę całkowitą n.
#
# Za pomocą pętli for oblicz sumę kwadratów
# wszystkich liczb całkowitych od 1 do n.
#
# Przykład:
# n = 4
#
# 1**2 + 2**2 + 3**2 + 4**2
# Wynik: 30





# =========================================================
# ZADANIE 9 - FUNKCJE MATEMATYCZNE
# =========================================================

# Napisz cztery funkcje:
#
# 1. dodawanie(a, b) - zwraca sumę dwóch liczb.
# 2. mnozenie(a, b) - zwraca iloczyn dwóch liczb.
# 3. srednia(a, b, c) - zwraca średnią trzech liczb.
# 4. czy_parzysta(a) - zwraca True, jeżeli liczba
#    jest parzysta, lub False w przeciwnym przypadku.
#
# W każdej funkcji wykorzystaj instrukcję return.
#
# Następnie wywołaj każdą funkcję i wypisz jej wynik.
#
# Przykładowe wywołania:
#
# dodawanie(4, 5)       -> 9
# mnozenie(3, 7)        -> 21
# srednia(2, 4, 6)      -> 4.0
# czy_parzysta(10)      -> True
# czy_parzysta(7)       -> False





# =========================================================
#                  CZĘŚĆ II - LISTY
# =========================================================


# =========================================================
# ZADANIE 10 - INDEKSOWANIE LISTY
# =========================================================

liczby = [12, 7, 18, 3, 25, 9, 14]

# 1. Wypisz pierwszy element listy.
# 2. Wypisz ostatni element listy.
# 3. Wypisz trzeci element listy.
# 4. Zmień drugi element listy na 100.
# 5. Dodaj liczbę 50 na końcu listy.
# 6. Wypisz długość listy.
# 7. Wypisz całą zmodyfikowaną listę.
#
# Oczekiwany wygląd końcowy listy:
# [12, 100, 18, 3, 25, 9, 14, 50]
#
# Podpowiedź: len(), append().





# =========================================================
# ZADANIE 11 - ITEROWANIE PO LIŚCIE
# =========================================================

temperatury = [18, 21, 19, 25, 23, 17, 20]

# 1. Wypisz wszystkie temperatury za pomocą indeksów.
#
#    Wykorzystaj:
#    for i in range(len(temperatury)):
#
# 2. Wypisz wszystkie temperatury bez używania indeksów.
#
#    Wykorzystaj:
#    for temperatura in temperatury:
#
# 3. Oblicz sumę wszystkich temperatur.
# 4. Oblicz średnią temperaturę.
# 5. Policz, ile temperatur przekracza 20 stopni.
#
# Nie korzystaj z funkcji sum().
#
# Oczekiwane wyniki:
# Suma: 143
# Średnia: około 20.43
# Temperatury powyżej 20 stopni: 3





# =========================================================
# ZADANIE 12 - PODZIAŁ LICZB NA DWIE LISTY
# =========================================================

liczby = [12, 5, 8, 7, 19, 24, 31, 40, 16, 3]

parzyste = []
nieparzyste = []

# Za pomocą pętli for przejdź przez wszystkie elementy
# listy liczby.
#
# 1. Dodaj liczby parzyste do listy parzyste.
# 2. Dodaj liczby nieparzyste do listy nieparzyste.
# 3. Wypisz obie listy.
# 4. Oblicz sumę liczb parzystych.
# 5. Oblicz sumę liczb nieparzystych.
# 6. Sprawdź, która lista zawiera więcej elementów.
#    Uwzględnij sytuację, gdy listy są równej długości.
#
# Oczekiwane wyniki:
#
# Parzyste: [12, 8, 24, 40, 16]
# Nieparzyste: [5, 7, 19, 31, 3]
#
# Suma parzystych: 100
# Suma nieparzystych: 65





# =========================================================
# ZADANIE 13 - ANALIZA OCEN UCZNIA
# =========================================================

oceny = [5, 3, 4, 2, 5, 1, 4, 6, 3, 5]

# Za pomocą pętli for:
#
# 1. Oblicz średnią wszystkich ocen.
# 2. Znajdź najwyższą ocenę.
# 3. Znajdź najniższą ocenę.
# 4. Policz, ile razy występuje ocena 5.
# 5. Policz, ile ocen jest większych od średniej.
# 6. Utwórz nową listę zawierającą wyłącznie
#    oceny pozytywne (od 2 do 6).
#
# Nie korzystaj z gotowych funkcji:
# sum(), min(), max(), count().
#
# Oczekiwane wyniki:
# Średnia: 3.8
# Najwyższa ocena: 6
# Najniższa ocena: 1
# Liczba piątek: 3
# Liczba ocen powyżej średniej: 6





# =========================================================
#                  CZĘŚĆ III - ZBIORY
# =========================================================


# =========================================================
# ZADANIE 14 - USUWANIE DUPLIKATÓW
# =========================================================

produkty = [
    "mleko",
    "chleb",
    "jajka",
    "mleko",
    "maslo",
    "chleb",
    "ser",
    "jajka",
    "mleko"
]

# 1. Zamień listę produktów na zbiór (set).
# 2. Wypisz wszystkie unikatowe produkty.
# 3. Policz liczbę produktów przed usunięciem duplikatów.
# 4. Policz liczbę unikatowych produktów.
# 5. Oblicz, ile powtarzających się elementów usunięto.
# 6. Zamień otrzymany zbiór ponownie na listę.
#
# Oczekiwane wyniki:
# Początkowa liczba produktów: 9
# Liczba unikatowych produktów: 5
# Liczba usuniętych duplikatów: 4
#
# Pamiętaj, że zbiór nie gwarantuje kolejności elementów.





# =========================================================
# ZADANIE 15 - UCZNIOWIE NA ZAJĘCIACH
# =========================================================

matematyka = {"Anna", "Marek", "Piotr", "Julia", "Kasia"}

informatyka = {"Marek", "Julia", "Tomasz", "Kasia", "Adam"}

# Wykorzystaj działania na zbiorach.
#
# 1. Znajdź uczniów uczęszczających na oba przedmioty.
# 2. Znajdź wszystkich uczniów uczęszczających
#    na przynajmniej jeden przedmiot.
# 3. Znajdź uczniów uczęszczających tylko na matematykę.
# 4. Znajdź uczniów uczęszczających tylko na informatykę.
# 5. Znajdź uczniów uczęszczających dokładnie
#    na jeden z tych dwóch przedmiotów.
# 6. Policz liczbę uczniów w każdym otrzymanym zbiorze.
#
# Podpowiedź:
# & - część wspólna zbiorów
# | - suma zbiorów
# - - różnica zbiorów
# ^ - różnica symetryczna
#
# Przykładowy wynik części wspólnej:
# {"Marek", "Julia", "Kasia"}





# =========================================================
# ZADANIE 16 - BAZA ADRESÓW E-MAIL
# =========================================================

newsletter = {
    "anna@gmail.com",
    "marek@gmail.com",
    "piotr@wp.pl",
    "kasia@onet.pl"
}

klienci_vip = {
    "anna@gmail.com",
    "piotr@wp.pl",
    "tomasz@gmail.com",
    "adam@interia.pl"
}

# 1. Dodaj do newslettera adres "julia@gmail.com".
# 2. Usuń z newslettera adres "marek@gmail.com".
# 3. Sprawdź, czy "anna@gmail.com" znajduje się
#    w zbiorze klientów VIP.
# 4. Utwórz zbiór wszystkich adresów e-mail.
# 5. Utwórz zbiór klientów VIP, którzy nie są
#    zapisani do newslettera.
# 6. Policz liczbę wszystkich unikatowych adresów.
# 7. Wypisz każdy adres e-mail w osobnym wierszu.
#
# Podpowiedź:
# add() - dodawanie elementu
# remove() - usuwanie elementu
# in - sprawdzanie przynależności do zbioru





# =========================================================
#                 CZĘŚĆ IV - SŁOWNIKI
# =========================================================


# =========================================================
# ZADANIE 17 - DANE UCZNIA
# =========================================================

uczen = {
    "imie": "Marek",
    "nazwisko": "Kowalski",
    "wiek": 18,
    "przedmiot": "informatyka",
    "oceny": [5, 4, 3, 5]
}

# 1. Wypisz imię i nazwisko ucznia.
# 2. Wypisz jego wiek.
# 3. Zmień wiek ucznia na 19.
# 4. Dodaj klucz "miasto" z wartością "Warszawa".
# 5. Dodaj klucz "czy_student" z wartością True.
# 6. Dodaj ocenę 6 do listy ocen.
# 7. Oblicz średnią ocen za pomocą pętli for.
# 8. Dodaj do słownika klucz "srednia_ocen"
#    z obliczoną wcześniej średnią.
# 9. Wypisz cały zmodyfikowany słownik.
#
# Oczekiwana średnia: 4.6





# =========================================================
# ZADANIE 18 - MAGAZYN SKLEPU
# =========================================================

magazyn = {
    "chleb": 20,
    "mleko": 15,
    "jajka": 30,
    "ser": 8,
    "maslo": 12
}

# Klucze słownika oznaczają nazwy produktów.
# Wartości oznaczają liczbę dostępnych sztuk.
#
# 1. Wypisz liczbę dostępnych sztuk mleka.
# 2. Dodaj nowy produkt "jogurt" w liczbie 10 sztuk.
# 3. Zwiększ liczbę dostępnych jajek o 20.
# 4. Zmniejsz liczbę dostępnych chlebów o 5.
# 5. Wypisz wszystkie nazwy produktów.
# 6. Wypisz wszystkie wartości słownika.
# 7. Wypisz nazwy produktów wraz z liczbą sztuk.
# 8. Oblicz łączną liczbę produktów w magazynie.
# 9. Wypisz produkty, których jest mniej niż 15 sztuk.
#
# Podpowiedź:
# magazyn.keys()   - wszystkie klucze
# magazyn.values() - wszystkie wartości
# magazyn.items()  - pary klucz-wartość
#
# Przykładowa pętla:
#
# for produkt, ilosc in magazyn.items():
#     print(produkt, ilosc)
#
# Oczekiwana łączna liczba sztuk: 110





# =========================================================
# ZADANIE 19 - ZLICZANIE WYSTĄPIEŃ ELEMENTÓW
# =========================================================

owoce = [
    "jablko",
    "banan",
    "jablko",
    "gruszka",
    "banan",
    "jablko",
    "pomarancza",
    "gruszka",
    "banan",
    "jablko"
]

licznik = {}

# Utwórz słownik, w którym:
# - kluczem będzie nazwa owocu,
# - wartością będzie liczba jego wystąpień na liście.
#
# Za pomocą pętli for:
#
# 1. Przejdź przez wszystkie elementy listy owoce.
# 2. Sprawdź, czy dany owoc znajduje się już w słowniku.
# 3. Jeżeli tak, zwiększ jego wartość o 1.
# 4. Jeżeli nie, dodaj nowy klucz z wartością 1.
# 5. Wypisz cały słownik.
# 6. Wypisz owoce, które występują więcej niż 2 razy.
# 7. Znajdź najczęściej występujący owoc.
#
# Oczekiwany słownik:
#
# {
#     "jablko": 4,
#     "banan": 3,
#     "gruszka": 2,
#     "pomarancza": 1
# }
#
# Najczęściej występujący owoc: jablko
#
# Podpowiedź:
# if owoc in licznik:





# =========================================================
# ZADANIE 20 - SYSTEM ANALIZY WYNIKÓW UCZNIÓW
# =========================================================

uczniowie = {
    "Anna": [5, 4, 5, 6],
    "Marek": [3, 4, 2, 3],
    "Julia": [6, 5, 6, 5],
    "Piotr": [2, 3, 2, 4],
    "Kasia": [4, 5, 4, 5]
}

# Zadanie podsumowujące cały dotychczasowy materiał.
#
# Słownik przechowuje:
# - jako klucz: imię ucznia,
# - jako wartość: listę jego ocen.
#
# CZĘŚĆ A - FUNKCJE
#
# 1. Napisz funkcję oblicz_srednia(oceny), która
#    przyjmuje listę ocen i zwraca średnią arytmetyczną.
#
#    Wykorzystaj pętlę for oraz return.
#
# CZĘŚĆ B - SŁOWNIKI
#
# 2. Dodaj nowego ucznia:
#    "Tomasz": [4, 3, 5, 4]
#
# 3. Dodaj ocenę 6 do listy ocen Anny.
#
# 4. Utwórz nowy pusty słownik o nazwie srednie.
#
# 5. Przejdź przez wszystkich uczniów i oblicz
#    średnią każdego z nich za pomocą swojej funkcji.
#
# 6. Zapisz wyniki w słowniku srednie.
#
# CZĘŚĆ C - LISTY
#
# 7. Utwórz listę zawierającą imiona uczniów,
#    których średnia wynosi co najmniej 4.5.
#
# 8. Znajdź ucznia z najwyższą średnią.
#
# CZĘŚĆ D - ZBIORY
#
# 9. Utwórz pusty zbiór unikatowe_oceny.
#
# 10. Dodaj do niego wszystkie oceny wszystkich uczniów.
#     Wykorzystaj dwie zagnieżdżone pętle for.
#
# 11. Wypisz wszystkie unikatowe oceny.
#
# CZĘŚĆ E - RAPORT KOŃCOWY
#
# 12. Wypisz raport zawierający:
#     - liczbę wszystkich uczniów,
#     - średnią każdego ucznia,
#     - imię najlepszego ucznia,
#     - najwyższą średnią,
#     - listę wyróżnionych uczniów (średnia >= 4.5),
#     - zbiór wszystkich unikatowych ocen.
#
# OCZEKIWANE WYNIKI:
#
# Liczba uczniów: 6
#
# Anna: 5.2
# Marek: 3.0
# Julia: 5.5
# Piotr: 2.75
# Kasia: 4.5
# Tomasz: 4.0
#
# Najlepszy uczeń: Julia
# Najwyższa średnia: 5.5
# Wyróżnieni uczniowie: ["Anna", "Julia", "Kasia"]
# Unikatowe oceny: {2, 3, 4, 5, 6}




