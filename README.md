# Redaktor ogłoszeń

Program skraca polskie ogłoszenia z docelowym limitem 80 znaków. Tryb `prosty` tworzy jeden szkic. Tryb `graf` może wykonać do dwóch dodatkowych prób.

## Test z symulatorem API

Symulator to mały serwer na Twoim komputerze (`127.0.0.1`). Odbiera żądanie redaktora i odsyła przygotowany tekst w formacie odpowiedzi OpenAI. Dzięki temu możesz sprawdzić przesyłanie ogłoszenia i ponawianie prób bez klucza API i opłat.

Otwórz PowerShell w katalogu projektu i uruchom demo.

```powershell
.\.venv\Scripts\python.exe src\demo.py graf
```

Wklej poniższe ogłoszenie i naciśnij Enter.

> W najbliższy piątek o godzinie 18 spotykamy się w bibliotece na wieczorze gier planszowych. Wstęp jest wolny.

Pierwszy szkic przekroczy 80 znaków. Redaktor poprosi o poprawkę i wyświetli drugi szkic mieszczący się w limicie. Symulator zwraca te same teksty o planszówkach dla każdego ogłoszenia. Serwer uruchamia się wraz z demem i kończy pracę po teście.

## Uruchomienie w PowerShellu

W katalogu projektu uruchom wybrany tryb, korzystając z przygotowanego środowiska `.venv`.

```powershell
.\.venv\Scripts\python.exe src\main.py prosty
```

```powershell
.\.venv\Scripts\python.exe src\main.py graf
```

Wklej ogłoszenie i naciśnij Enter. Jeśli zmienna `OPENAI_API_KEY` jest pusta, program poprosi w terminalu o klucz i ukryje wpisywane znaki. Przy przekazywaniu tekstu potokiem ustaw tę zmienną przed uruchomieniem programu. Redakcja wymaga połączenia z API OpenAI i dostępu do modelu `gpt-5.4-mini`. Przykładowe teksty znajdziesz w [przyklady/ogloszenia.txt](przyklady/ogloszenia.txt).

## Instalacja na nowym komputerze

Zainstaluj Pythona 3.13, otwórz PowerShell w katalogu projektu i utwórz środowisko.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
