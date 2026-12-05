import random


def generuj_kod(dlugosc: int = 5, unikalne: bool = False) -> list[str]:
    """Losuje kod z cyfr 0-9 jako listę stringów (z powtórzeniami lub bez)."""
    if unikalne:
        # random.sample od razu zwraca listę unikalnych elementów
        return random.sample("0123456789", k=dlugosc)

    # random.choices losuje ze zwracaniem z podanego napisu i zwraca listę znaków
    return random.choices("0123456789", k=dlugosc)