from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from redaktor import LIMIT_ZNAKOW, PustaOdpowiedz, redaguj

MAKS_WERSJI = 3  # Pierwszy szkic i dwie możliwe poprawki.


class Stan(TypedDict):
    oryginal: str
    szkic: str
    wersja: int
    dlugosc: int


def zmierz(stan: Stan):
    dlugosc = len(stan["szkic"])
    print(f'Wersja {stan["wersja"]}: {dlugosc}/{LIMIT_ZNAKOW} znaków.')
    return {"dlugosc": dlugosc}


def co_dalej(stan: Stan):
    if 0 < stan["dlugosc"] <= LIMIT_ZNAKOW or stan["wersja"] >= MAKS_WERSJI:
        return END
    return "pisz"


def uruchom_graf(redaktor, oryginal: str) -> str:
    def pisz(stan: Stan):
        try:
            szkic = redaguj(redaktor, stan["oryginal"], stan["szkic"])
        except PustaOdpowiedz:
            szkic = ""
        return {"szkic": szkic, "wersja": stan["wersja"] + 1}

    graf = StateGraph(Stan)
    graf.add_node("pisz", pisz)
    graf.add_node("zmierz", zmierz)

    graf.add_edge(START, "pisz")
    graf.add_edge("pisz", "zmierz")
    graf.add_conditional_edges("zmierz", co_dalej, ["pisz", END])

    aplikacja = graf.compile()
    wynik = aplikacja.invoke({
        "oryginal": oryginal,
        "szkic": "",
        "wersja": 0,
        "dlugosc": 0,
    })
    if not wynik["szkic"]:
        raise PustaOdpowiedz(
            f"Ostatnia z {MAKS_WERSJI} prób redakcji zwróciła pustą odpowiedź."
        )
    return wynik["szkic"]
