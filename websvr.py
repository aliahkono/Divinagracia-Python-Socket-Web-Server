import socket
import threading
import os

HOST = 'localhost'
PORT = 8080
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# -----------------------------
# Determine Content-Type
# -----------------------------
def get_content_type(path):
    if path.endswith(".html"):
        return "text/html"
    elif path.endswith(".jpg") or path.endswith(".jpeg"):
        return "image/jpeg"
    elif path.endswith(".png"):
        return "image/png"
    elif path.endswith(".mp3"):
        return "audio/mpeg"
    elif path.endswith(".mp4"):
        return "video/mp4"
    else:
        return "application/octet-stream"





# -----------------------------
# Handle Each Client
# -----------------------------
def handle_client(client_socket):
    try:
        # Read full request headers (loop until CRLFCRLF)
        client_socket.settimeout(1.0)
        data = b""
        while True:
            try:
                chunk = client_socket.recv(4096)
                if not chunk:
                    break
                data += chunk
                if b"\r\n\r\n" in data:
                    break
            except socket.timeout:
                break

        if not data:
            return

        try:
            request = data.decode("utf-8", errors="replace")
        except Exception:
            request = data.decode("latin-1", errors="replace")
        print(request.splitlines()[0] if request else "<empty request>")

        # Parse request line and headers
        request_lines = request.splitlines()
        request_line = request_lines[0]
        parts = request_line.split()
        if len(parts) < 3:
            # Malformed request
            client_socket.sendall(b"HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n")
            return

        method, raw_path, _ = parts
        if method.upper() != "GET":
            client_socket.sendall(b"HTTP/1.1 405 Method Not Allowed\r\nAllow: GET\r\nConnection: close\r\n\r\n")
            return

        # Strip query string and decode percent-encoding
        from urllib.parse import unquote, urlsplit
        path = urlsplit(raw_path).path
        path = unquote(path)

        # Parse Range header if present
        range_header = None
        for line in request_lines[1:]:
            if line.lower().startswith("range:"):
                range_header = line.split(":", 1)[1].strip()
                break

        # Route mapping
        if path == "/":
            path = "/static/index.html"
        elif path == "/index":
            path = "/static/index.html"
        elif path == "/about":
            path = "/static/about.html"
        elif path == "/media":
            path = "/static/media.html"
        elif path == "/static" or path == "/static/":
            path = "/static/index.html"
        elif not path.startswith("/static/"):
            if path.endswith((".jpg", ".jpeg", ".png", ".mp3", ".mp4")):
                path = "/static" + path

        # SERVE FILES
        file_path = os.path.join(BASE_DIR, path.lstrip("/"))

        # If path is a directory, look for index.html
        if os.path.isdir(file_path):
            file_path = os.path.join(file_path, "index.html")

        if os.path.exists(file_path) and os.path.isfile(file_path):
            file_size = os.path.getsize(file_path)
            content_type = get_content_type(file_path)
            # add charset for HTML
            if content_type == "text/html":
                content_type += "; charset=utf-8"

            # Handle Range requests for video/audio streaming
            if range_header and range_header.startswith("bytes="):
                range_spec = range_header.replace("bytes=", "")
                range_parts = range_spec.split("-")
                try:
                    start = int(range_parts[0]) if range_parts[0] else 0
                except ValueError:
                    start = 0
                try:
                    end = int(range_parts[1]) if len(range_parts) > 1 and range_parts[1] else file_size - 1
                except ValueError:
                    end = file_size - 1
                if start < 0:
                    start = 0
                if end >= file_size:
                    end = file_size - 1
                if start > end:
                    client_socket.sendall(b"HTTP/1.1 416 Range Not Satisfiable\r\nConnection: close\r\n\r\n")
                    return

                with open(file_path, "rb") as f:
                    f.seek(start)
                    body = f.read(end - start + 1)

                response_header = (
                    "HTTP/1.1 206 Partial Content\r\n"
                    f"Content-Type: {content_type}\r\n"
                    f"Content-Length: {len(body)}\r\n"
                    f"Content-Range: bytes {start}-{end}/{file_size}\r\n"
                    "Accept-Ranges: bytes\r\n"
                    "Connection: close\r\n\r\n"
                )
            else:
                with open(file_path, "rb") as f:
                    body = f.read()

                response_header = (
                    "HTTP/1.1 200 OK\r\n"
                    f"Content-Type: {content_type}\r\n"
                    f"Content-Length: {len(body)}\r\n"
                    "Accept-Ranges: bytes\r\n"
                    "Connection: close\r\n\r\n"
                )
        else:
            body = b"<h1>404 Not Found</h1>"
            content_type = "text/html; charset=utf-8"
            response_header = (
                "HTTP/1.1 404 Not Found\r\n"
                f"Content-Type: {content_type}\r\n"
                f"Content-Length: {len(body)}\r\n"
                "Connection: close\r\n\r\n"
            )

        client_socket.sendall(response_header.encode("utf-8") + body)

    except Exception as e:
        print("Error:", e)

    finally:
        client_socket.close()


# -----------------------------
# Start Server
# -----------------------------
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Server running at http://{HOST}:{PORT}")

while True:
    client_socket, addr = server_socket.accept()
    print("Connection from", addr)

    thread = threading.Thread(target=handle_client, args=(client_socket,))
    thread.daemon = True
    thread.start()
