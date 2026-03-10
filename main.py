from http.server import HTTPServer, BaseHTTPRequestHandler
import json

data = [{"name": "azim", "age": 50}]


class SimpleAPI(BaseHTTPRequestHandler):
    def _set_headers(self, status_code=200, content_type="application/json"):
        try:
            self.send_response(status_code)
            self.send_header("Content-type", content_type)
            self.end_headers()
        except Exception as e:
            print("Header Error - ", e)

    def do_GET(self):
        try:
            if self.path == "/item":
                self._set_headers()
                response = json.dumps(data)
                self.wfile.write(response.encode("utf-8"))
        except Exception as e:
            self._set_headers(404)
            response = json.dumps({"error": "Route not found"})
            self.wfile.write(response.encode("utf-8"))

    def do_POST(self):
        try:
            if self.path == "/item":
                content_length = int(self.headers.get("Content-length", 0))
                body = self.rfile.read(content_length)

                new_item = json.loads(body)

                if "name" not in new_item or "age" not in new_item:
                    raise ValueError("Missing name or age")

                data.append(new_item)

                self._set_headers(201)
                response = json.dumps({"message": "Item created successfully"})
                self.wfile.write(response.encode("utf-8"))

        except Exception as e:
            print(e)
            self._set_headers(404)
            response = json.dumps({"error": "Route not found"})
            self.wfile.write(response.encode("utf-8"))


def run(server_class=HTTPServer, handler_class=SimpleAPI, port=8000):
    server_port = ("", port)
    http = server_class(server_port, handler_class)
    print("Server running on 8000")
    http.serve_forever()


if __name__ == "__main__":
    run()
