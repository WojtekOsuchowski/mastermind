from interfejs import draw_board, get_player_guess, show_game_over
from logika import ocen_probe
from silnik import generuj_kod


def main():
    code_length = 5
    max_attempts = 7
    secret_code = generuj_kod(dlugosc=code_length, unikalne=False)
    history = []
    is_win = False

    for _ in range(max_attempts):
        draw_board(
            history=history,
            max_attempts=max_attempts,
            code_length=code_length,
        )
        guess = get_player_guess(code_length)
        statuses = ocen_probe(secret_code, guess)
        history.append((guess, statuses))

        if all(status == "green" for status in statuses):
            is_win = True
            break

    draw_board(
        history=history,
        max_attempts=max_attempts,
        code_length=code_length,
    )
    show_game_over(
        is_win=is_win,
        attempts_used=len(history),
        max_attempts=max_attempts,
        secret_code=secret_code,
    )


if __name__ == "__main__":
    main()