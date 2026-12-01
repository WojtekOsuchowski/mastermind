def logika_aplikacji():
    poprawny_wynik = ["3", "6", "7", "8", "9"] # przykładowa tabela sprawdzająca działanie
    licznik_prob = 0;
    tab_pozycja=[False, False, False,False,False] # tabela przechowywująca pozycję liczby
    # dopóki wszystkie pozycje nie będą poprawne kod będzie się wykonywał
    while tab_pozycja[0] != True or tab_pozycja[1] != True or tab_pozycja[2] != True or tab_pozycja[3] != True or tab_pozycja[4] != True:
        wynik_gracza =""
        while len(wynik_gracza) != 5: # dopóki gracz nie poda 5 cyfr program się nie wykona
            wynik_gracza = input("\nWpisz swoją odpowiedź składającą się z 5 cyfr: ")
        tab_pozycja = [False, False, False, False, False] # wyzerowanie pozycji
        licznik_prob += 1
        for i in range(len(poprawny_wynik)): # przejście po wszystkich elementach tabeli i sprawdzenie czy jest na dobrej pozycji
            if wynik_gracza[i] == poprawny_wynik[i]: # poprawna pozycja
                tab_pozycja[i] = True # zmiana w tabeli z pozycjami
                print(f"{wynik_gracza[i]} - dobra pozycja")# wypisanie, że pozycja jest w dobrym miejscu
                continue
            else:
                inna_pozycja = False
                for j in range(len(tab_pozycja)):
                    if not tab_pozycja[j]:
                        if i != j and wynik_gracza[i] == poprawny_wynik[j]:
                            inna_pozycja = True
                            break
                if inna_pozycja: print(f"{wynik_gracza[i]} - zła pozycja, ale dobra liczba")
                else:print(f"{wynik_gracza[i]} - zła pozycja")


    print(f"\n===============================\nGRATULACJE WYGRAŁEŚ!!!!!!\nIlość prób: {licznik_prob}\nPoprawny wynik to: {wynik_gracza}\n===============================") # Komunikat o wygranej po wyjściu ze wszystkich pętli





logika_aplikacji() # wywolanie funkcji
