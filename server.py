import http.server
import socketserver
import os

PORT = 8765
os.chdir(r"C:\Users\ll152\AppData\Roaming\@opensquilla\desktop-electron\opensquilla\workspace\mitsuha-blog")

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"博客已启动: http://127.0.0.1:{PORT}/")
    httpd.serve_forever()
