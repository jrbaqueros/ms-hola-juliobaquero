import os
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

CHAO_URL = os.getenv(
    "CHAO_URL",
    "http://host.docker.internal:8000"
)

class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/hola":

            respuesta = urllib.request.urlopen(
                f"{CHAO_URL}/chao"
            ).read().decode()

            texto = f"hola > {respuesta}"

            self.send_response(200)
            self.end_headers()

            self.wfile.write(texto.encode())

        elif self.path == "/live":

            self.send_response(200)
            self.end_headers()

            self.wfile.write(b"ok")

        else:

            self.send_response(404)
            self.end_headers()

print("Servidor ms-hola iniciado")

HTTPServer(
    ("0.0.0.0", 8000),
    Handler
).serve_forever()