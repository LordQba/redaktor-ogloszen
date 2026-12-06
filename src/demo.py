"""Uruchom redaktor z lokalnym symulatorem odpowiedzi OpenAI."""

import json
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread


DLUGI_SZKIC = (
    "W najbliższy piątek o godzinie 18 zapraszamy do biblioteki na wieczór "
    "gier planszowych. Wstęp wolny."
)
KROTKI_SZKIC = "W piątek o 18 w bibliotece wieczór planszówek. Wstęp wolny."


class SymulatorAPI(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/v1/chat/completions":
            self.send_error(404)
            return

        try:
            dane = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            model = dane["model"]
        except (ValueError, KeyError, TypeError):
            self.send_error(400)
            return

        szkic = next(self.server.szkice, KROTKI_SZKIC)
        odpowiedz = {
            "id": "chatcmpl-demo",
            "object": "chat.completion",
            "created": 0,
            "model": model,
            "choices": [{
                "index": 0,
                "message": {"role": "assistant", "content": szkic},
                "finish_reason": "stop",
            }],
        }
        tresc = json.dumps(odpowiedz, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(tresc)))
        self.end_headers()
        self.wfile.write(tresc)


def main():
    with HTTPServer(("127.0.0.1", 0), SymulatorAPI) as serwer:
        serwer.szkice = iter((DLUGI_SZKIC, KROTKI_SZKIC))
        adres = f"http://127.0.0.1:{serwer.server_port}/v1"
        # Osobny proces korzysta wyłącznie z testowej konfiguracji API.
        srodowisko = {
            nazwa: wartosc for nazwa, wartosc in os.environ.items()
            if not nazwa.upper().startswith(("OPENAI_", "LANGSMITH_", "LANGCHAIN_"))
        }
        srodowisko.update(OPENAI_API_KEY="demo", OPENAI_BASE_URL=adres, NO_PROXY="127.0.0.1")
        print("Demo lokalne. Symulator zwraca gotowe szkice o planszówkach.", flush=True)
        Thread(target=serwer.serve_forever, daemon=True).start()
        try:
            program = Path(__file__).with_name("main.py")
            return subprocess.run([sys.executable, program, *sys.argv[1:]], env=srodowisko).returncode
        finally:
            serwer.shutdown()


if __name__ == "__main__":
    sys.exit(main())
