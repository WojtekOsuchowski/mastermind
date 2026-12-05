import os
import sys

# Kody kolorow ANSI do kolorowania tla i tekstu w konsoli
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN_BG = "\033[42m\033[30m"
YELLOW_BG = "\033[43m\033[30m"
RED_BG = "\033[41m\033[97m"
NEUTRAL_BG = "\033[100m\033[97m"


def clear_console():
    # Czysci ekran konsoli i ustawia kursor na samej gorze
    if os.name == "nt":
        os.system("cls")
    print("\033[2J\033[H", end="")
    sys.stdout.flush()


def get_color_for_status(status):
    # Zwraca odpowiedni kod koloru w zaleznosci od statusu danej cyfry
    if status == "green":
        return GREEN_BG
    elif status == "yellow":
        return YELLOW_BG
    elif status == "red":
        return RED_BG
    else:
        return NEUTRAL_BG


def render_slot_row(digits, statuses=None):
    # Rysuje jeden wiersz osobnych okienek dla podanych cyfr
    # Jesli statuses = None, okienka maja neutralny szary kolor
    if statuses is None:
        statuses = []
        for _ in digits:
            statuses.append(None)

    top_parts = []
    middle_parts = []
    bottom_parts = []

    # Budowanie kazdego okna osobno
    for index in range(len(digits)):
        digit = digits[index]
        status = statuses[index]
        color = get_color_for_status(status)

        top_box = color + " +---+ " + RESET
        middle_box = color + " | " + str(digit) + " | " + RESET
        bottom_box = color + " +---+ " + RESET

        top_parts.append(top_box)
        middle_parts.append(middle_box)
        bottom_parts.append(bottom_box)

    # Laczymy osobne okienka w trzy linie tekstu z odstepami miedzy nimi
    top_line = "  ".join(top_parts)
    middle_line = "  ".join(middle_parts)
    bottom_line = "  ".join(bottom_parts)

    return top_line + "\n" + middle_line + "\n" + bottom_line


def draw_board(history, max_attempts, code_length, current_digits=None):
    # Czysci konsole i rysuje cala plansze: naglowek, poprzednie proby i aktualny wiersz
    clear_console()

    current_attempt_number = len(history) + 1
    if current_attempt_number > max_attempts:
        current_attempt_number = max_attempts

    print(BOLD + "=== MASTERMIND | Proba " + str(current_attempt_number) + "/" + str(max_attempts) + " ===" + RESET)
    print("Legenda: [zielony] dobre miejsce | [zolty] zle miejsce | [czerwony] brak")
    print()

    # Wypisuje wszystkie dotychczasowe zatwierdzone proby gracza
    attempt_index = 1
    for guess, statuses in history:
        print("Proba " + str(attempt_index) + ":")
        print(render_slot_row(guess, statuses))
        print()
        attempt_index = attempt_index + 1

    # Rysuje pusty lub podgladowy wiersz dla aktualnej proby, jesli gra jeszcze trwa
    if len(history) < max_attempts:
        if current_digits is not None:
            preview_digits = current_digits
        else:
            preview_digits = []
            for _ in range(code_length):
                preview_digits.append(" ")

        print("Twoja obecna kombinacja:")
        print(render_slot_row(preview_digits, None))
        print()


def get_player_guess(code_length):
    # Pobiera od gracza poprawne dane i zwraca je jako liste cyfr
    # tutaj trzeba podmienic sposob pobierania wyboru gracza na dane z waszych branchów
    while True:
        user_input = input("Podaj " + str(code_length) + " cyfr (0-9) i wcisnij Enter: ")
        user_input = user_input.strip()

        # Sprawdzamy czy dlugosc sie zgadza i czy wpisane znaki to same cyfry
        if len(user_input) == code_length and user_input.isdigit():
            player_guess = []
            for char in user_input:
                player_guess.append(char)
            return player_guess
        else:
            print("Blad: wpisz dokladnie " + str(code_length) + " cyfr (tylko znaki 0-9).")


def show_game_over(is_win, attempts_used, max_attempts, secret_code):
    # Wyswietla podsumowanie konca gry i pokazuje sekretny kod wylosowany przez komputer.
    # secret_code powinien pochodzic z brancha silnik-losujacy
    print("=" * 36)
    if is_win:
        print(BOLD + "WYGRANA! Odgadles kod w " + str(attempts_used) + " probie." + RESET)
    else:
        print(BOLD + "PRZEGRANA! Wykorzystano wszystkie " + str(max_attempts) + " proby." + RESET)

    print("Poprawny kod:")
    green_statuses = []
    for _ in secret_code:
        green_statuses.append("green")
    print(render_slot_row(secret_code, green_statuses))
    print("=" * 36)


def run_demo_preview():
    # Funkcja testowa tylko do sprawdzenia wygladu interfejsu bez innych branchy
    # Przy laczeniu z reszta projektu te przykladowe dane musimy zastapic
    computer_choice = ["3", "6", "7", "8", "9"]
    sample_player_guess_1 = ["1", "2", "3", "4", "5"]
    sample_statuses_1 = ["red", "red", "yellow", "red", "red"]

    sample_player_guess_2 = ["3", "6", "7", "9", "8"]
    sample_statuses_2 = ["green", "green", "green", "yellow", "yellow"]

    history = [
        (sample_player_guess_1, sample_statuses_1),
        (sample_player_guess_2, sample_statuses_2),
    ]

    draw_board(history=history, max_attempts=7, code_length=5)
    show_game_over(
        is_win=False,
        attempts_used=2,
        max_attempts=7,
        secret_code=computer_choice,
    )

if __name__ == "__main__":
    # Uruchamia lokalny podglad interfejsu po bezposrednim odpaleniu tego pliku
    run_demo_preview()