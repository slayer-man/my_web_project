from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HOST_NAME = "localhost"
SERVER_PORT = 8080

ROUTES = {
    "/": "templates/index.html",
    "/category": "templates/category.html",
    "/catalog": "templates/catalog.html",
    "/contacts": "templates/contacts.html",
}


class MyServer(BaseHTTPRequestHandler):
    """Обработчик HTTP-запросов."""

    def _get_file_content(self, filepath: str) -> str:
        """Чтение файла с помощью контекстного менеджера."""
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read()

    def _send_response(self, content: str, content_type: str = "text/html; charset=utf-8", status_code: int = 200) -> None:
        """Отправка ответа с нужным заголовком и статусом."""
        self.send_response(status_code)
        self.send_header("Content-type", content_type)
        self.end_headers()
        self.wfile.write(bytes(content, "utf-8"))

    def do_GET(self) -> None:
        """Обработка GET-запросов."""
        if self.path == "/static/bootstrap.min.css":
            css_content = self._get_file_content("static/bootstrap.min.css")
            self._send_response(css_content, content_type="text/css; charset=utf-8", status_code=200)
            return

        template_path = ROUTES.get(self.path)
        if template_path:
            html_content = self._get_file_content(template_path)
            self._send_response(html_content, status_code=200)
        else:
            html_content = self._get_file_content("templates/404.html")
            self._send_response(html_content, status_code=404)

    def do_POST(self) -> None:
        """Обработка POST-запросов и вывод данных в консоль."""
        content_length = int(self.headers.get("Content-Length", 0))
        post_data_bytes = self.rfile.read(content_length)
        post_data_str = post_data_bytes.decode("utf-8")
        parsed_data = parse_qs(post_data_str)

        print("\n--- Получен новый POST-запрос ---")
        print(f"Сырые данные: {post_data_str}")
        print(f"Распарсенные данные: {parsed_data}")
        print("---------------------------------\n")

        html_content = self._get_file_content("templates/contacts.html")
        self._send_response(html_content, status_code=200)


if __name__ == "__main__":
    web_server = HTTPServer((HOST_NAME, SERVER_PORT), MyServer)
    print(f"Сервер запущен: http://{HOST_NAME}:{SERVER_PORT}")

    try:
        web_server.serve_forever()
    except KeyboardInterrupt:
        pass

    web_server.server_close()
    print("Сервер остановлен.")
