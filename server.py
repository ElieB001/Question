import http.server
import socketserver
import webbrowser
from pathlib import Path

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    # On sert le dossier courant
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)

if __name__ == "__main__":
    url = f"http://localhost:{PORT}/index.html"
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("✅ Site lancé ! Ouvre ce lien dans ton navigateur :")
        print(url)
        try:
            webbrowser.open(url)
        except:
            pass
        httpd.serve_forever()