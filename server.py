from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer

PORT = 5500

with TCPServer(("", PORT), SimpleHTTPRequestHandler) as httpd:
    print(f"Server running at http://127.0.0.1:{PORT}")
    httpd.serve_forever()