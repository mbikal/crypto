from http.server import BaseHTTPRequestHandler, HTTPServer

class WebHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"<h1>Hello, World!</h1>")

server = HTTPServer(('0.0.0.0', 8080), WebHandler)
print('Starting server at http://0.0.0.0:8080')
server.serve_forever()
