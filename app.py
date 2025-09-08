from http.server import BaseHTTPRequestHandler, HTTPServer
import os, mimetypes

ROUTES = {
    '/': 'index.html',
    '/catalog': 'catalog.html',
    '/categories': 'categories.html',
    '/cart': 'cart.html',
    '/contacts': 'contacts.html',
    '/profile': 'profile.html',
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split('?')[0]

        # Static files under /static/
        if path.startswith('/static/'):
            file_path = path.lstrip('/')
            if os.path.isfile(file_path):
                self.send_response(200)
                mime, _ = mimetypes.guess_type(file_path)
                self.send_header('Content-type', mime or 'application/octet-stream')
                self.end_headers()
                with open(file_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'Not found')
            return

        # HTML routes
        file = ROUTES.get(path, None)
        if not file:
            file = 'index.html'
            self.send_response(404)
        else:
            self.send_response(200)

        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        try:
            with open(file, 'r', encoding='utf-8') as f:
                self.wfile.write(f.read().encode('utf-8'))
        except FileNotFoundError:
            self.wfile.write(b'<!doctype html><html><meta charset="utf-8"><body><h1>File not found</h1></body></html>')

if __name__ == '__main__':
    host, port = '0.0.0.0', 8000
    print(f'Open http://127.0.0.1:{port}')
    HTTPServer((host, port), Handler).serve_forever()
