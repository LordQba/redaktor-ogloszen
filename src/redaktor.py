from pathlib import Path

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

LIMIT_ZNAKOW = 80
PLIK_PROMPTU = Path(__file__).resolve().parents[1] / "prompty" / "redaktor.md"


class PustaOdpowiedz(ValueError):
    """Model zakończył generowanie bez tekstu ogłoszenia."""


def zbuduj_redaktora():
    instrukcja = PLIK_PROMPTU.read_text(encoding="utf-8")
    prompt = ChatPromptTemplate.from_messages([
        ("system", instrukcja),
        ("human", "Tekst źródłowy:\n{oryginal}\n\n{polecenie}"),
    ])
    model = init_chat_model("openai:gpt-5.4-mini")
    return prompt | model | StrOutputParser()


def redaguj(redaktor, oryginal: str, poprzedni_szkic: str = "") -> str:
    polecenie = "Napisz pierwszą wersję ogłoszenia."
    if poprzedni_szkic:
        polecenie = (
            f"Poprzednia wersja ma {len(poprzedni_szkic)} znaków. "
            f"Skróć ją do limitu {LIMIT_ZNAKOW} znaków.\n"
            f"Poprzednia wersja: {poprzedni_szkic}"
        )

    szkic = redaktor.invoke({
        "oryginal": oryginal,
        "polecenie": polecenie,
        "limit": LIMIT_ZNAKOW,
    }).strip()
    if not szkic:
        raise PustaOdpowiedz("Model zwrócił pustą odpowiedź.")
    return szkic
