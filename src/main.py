import argparse
import os
import sys
from getpass import getpass

from openai import APIConnectionError, APIStatusError, AuthenticationError

from graf import uruchom_graf
from redaktor import LIMIT_ZNAKOW, PustaOdpowiedz, redaguj, zbuduj_redaktora


def main():
    parser = argparse.ArgumentParser(description="Redaktor krótkich ogłoszeń")
    parser.add_argument("tryb", choices=["prosty", "graf"])
    tryb = parser.parse_args().tryb

    try:
        oryginal = input("Wklej ogłoszenie i naciśnij Enter:\n").strip()
    except EOFError:
        oryginal = ""
    if not oryginal:
        parser.exit(1, "Wpisz przynajmniej jedno zdanie.\n")

    if not os.getenv("OPENAI_API_KEY", "").strip():
        if not sys.stdin.isatty():
            parser.exit(1, "Ustaw OPENAI_API_KEY lub uruchom program w terminalu, aby wpisać klucz.\n")
        try:
            klucz = getpass("Klucz OpenAI API (wpis ukryty): ").strip()
        except EOFError:
            klucz = ""
        if not klucz:
            parser.exit(1, "Do wywołania modelu potrzebny jest klucz API.\n")
        os.environ["OPENAI_API_KEY"] = klucz

    try:
        redaktor = zbuduj_redaktora()
        if tryb == "prosty":
            wynik = redaguj(redaktor, oryginal)
        else:
            wynik = uruchom_graf(redaktor, oryginal)
    except PustaOdpowiedz as blad:
        parser.exit(1, f"{blad}\n")
    except AuthenticationError:
        parser.exit(1, "OpenAI odrzuciło klucz API. Sprawdź używany klucz.\n")
    except APIConnectionError:
        parser.exit(1, "Nie udało się połączyć z API OpenAI. Sprawdź połączenie.\n")
    except APIStatusError as blad:
        parser.exit(1, f"API OpenAI zwróciło błąd HTTP {blad.status_code}.\n")

    print(f"\n{wynik}\n\nDługość: {len(wynik)}/{LIMIT_ZNAKOW} znaków.")
    if len(wynik) > LIMIT_ZNAKOW:
        print("Końcowa wersja przekracza limit.")


if __name__ == "__main__":
    main()
