def logika_aplikacji():
    poprawny_wynik = ["3", "6", "7", "8", "9"] # przykładowa tabela sprawdzająca działanie
    licznik_prob = 0 # dodanie licznika prób
    tab_pozycja=[False, False, False,False,False] # tabela przechowująca pozycję liczby

    # dopóki wszystkie pozycje nie będą poprawne kod będzie się wykonywał
    while tab_pozycja[0] != True or tab_pozycja[1] != True or tab_pozycja[2] != True or tab_pozycja[3] != True or tab_pozycja[4] != True:
        wynik_gracza =""
        if licznik_prob == 7: break # maksymalna ilość prób 7
        while len(wynik_gracza) != 5: # dopóki gracz nie poda 5 cyfr program się nie wykona
            wynik_gracza = input("\nWpisz swoją odpowiedź składającą się z 5 cyfr: ")

        tab_pozycja = [False, False, False, False, False] # wyzerowanie pozycji
        pozostale = poprawny_wynik.copy() # skopiowanie poprawnego wyniku dla szukania powtórzeń
        licznik_prob += 1

        for i in range(len(poprawny_wynik)): # przejście po wszystkich elementach tabeli i sprawdzenie czy jest na dobrej pozycji
            if wynik_gracza[i] == poprawny_wynik[i]: # poprawna pozycja
                tab_pozycja[i] = True # zmiana w tabeli z pozycjami
                pozostale[i] = "-1" #oznaczamy cyfrę jako wykorzystaną (dowolny znak poza cyframi od 0 do 9)
                continue

        for i in range(len(poprawny_wynik)): # pętla wypisująca wyniki i sprawdzająca inne pozycje
            if tab_pozycja[i]: #jeśli wynik jest na dobrym miejscu wypisujemy
                print(f"{wynik_gracza[i]} - dobra pozycja") # wypisanie, że pozycja jest w dobrym miejscu
            else:
                inna_pozycja = False
                for j in range(len(pozostale)):
                    # jeśli indeks nie jest wykorzystany oraz "i" i "j" nie są takie same, oraz wynik gracza jest taki sam jak wynik w tablicy z niewykorzystanymi liczbami
                    if pozostale[j] != "-1" and i != j and wynik_gracza[i] == pozostale[j]:
                        inna_pozycja = True #ustawiamy, że liczba znajduje się w innym miejscu
                        pozostale[j] = "-1"  #oznaczamy liczbę jako wykorzystaną
                        break
                if inna_pozycja: print(f"{wynik_gracza[i]} - zła pozycja, ale dobra liczba")
                else:print(f"{wynik_gracza[i]} - zła pozycja")
    if all(tab_pozycja) and licznik_prob <= 7: # jeśli wszystkie wartości z tablicy z pozycjami to true i gracz miał maksymalnie 7 prób to wygrywa
        print(f"\n===============================\nGRATULACJE WYGRAŁEŚ!!!!!!\nIlość prób: {licznik_prob}\nPoprawny wynik to: {wynik_gracza}\n===============================")  # Komunikat o wygranej po wyjściu ze wszystkich pętli
    else:
        print(f"\n===============================\nPRZEGRAŁEŚ :(\nIlość prób: {licznik_prob}\nPoprawny wynik to: {poprawny_wynik}\n===============================")



logika_aplikacji() # wywolanie funkcji
