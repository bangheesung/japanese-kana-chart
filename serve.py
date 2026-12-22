"""일본어 가나 페이지를 이 PC와 같은 와이파이의 휴대폰에 보여 주는 서버.

index.html 하나만 공개하고, 접속 기록은 출력하지 않는다.
"""
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 5178
PAGE = Path(__file__).with_name("index.html")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self, body=True):
        if self.path.split("?")[0] not in ("/", "/index.html"):
            self.send_error(404)
            return
        data = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if body:
            self.wfile.write(data)

    def do_HEAD(self):
        self.do_GET(body=False)

    def log_message(self, *args):
        pass


def lan_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("192.0.2.1", 80))  # 실제로 보내지 않고 사용할 주소만 알아낸다
            return s.getsockname()[0]
        except OSError:
            return "127.0.0.1"


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"PC:     http://127.0.0.1:{PORT}/")
    print(f"휴대폰: http://{lan_ip()}:{PORT}/  (같은 와이파이)")
    print("이 창을 닫으면 서버가 꺼집니다.")
    server.serve_forever()
