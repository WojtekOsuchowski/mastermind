def logika_aplikacji():
    poprawny_wynik = ["3", "6", "7", "8", "9"] # przykładowa tabela sprawdzająca działanie
    tab_pozycja=[False, False, False,False,False] # tabela przechowywująca pozycję liczby
    # dopóki wszystkie pozycje nie będą poprawne kod będzie się wykonywał
    while tab_pozycja[0] != True or tab_pozycja[1] != True or tab_pozycja[2] != True or tab_pozycja[3] != True or tab_pozycja[4] != True:
        wynik_gracza =""
        while len(wynik_gracza) != 5: # dopóki gracz nie poda 5 cyfr program się nie wykona
            wynik_gracza = input("Wpisz swoją odpowiedź składającą się z 5 cyfr: ")
        tab_pozycja = [False, False, False, False, False] # wyzerowanie pozycji
        for i in range(len(poprawny_wynik)): # przejście po wszystkich elementach tabeli
            if wynik_gracza[i] == poprawny_wynik[i]: # poprawna pozycja
                tab_pozycja[i] = True # zmiana w tabeli z pozycjami
                print(f"{wynik_gracza[i]} - dobra pozycja") # wypisanie, że pozycja jest w dobrym miejscu


    print(f"GRATULACJE WYGRAŁEŚ!!!!!!\nPoprawny wynik to: {poprawny_wynik}") # Komunikat o wygranej po wyjściu ze wszystkich pętli





logika_aplikacji() # wywolanie funkcji
