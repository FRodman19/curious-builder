#!/usr/bin/env python3
"""Screens Before Code: show the pages on this computer when the tool you use cannot publish them.

    python3 serve.py                 # serves ./screens on the first free port from 8400
    python3 serve.py path/to/screens --port 8456 --open

Prints the address to open. The address opens index.html (the page being decided);
pages.html is the board with every page. Stops with Ctrl+C. Only this computer can see it
(it listens on 127.0.0.1). Standard library only: no install.
"""
import argparse, functools, http.server, os, socket, sys, webbrowser


def free_port(start):
    for port in range(start, start + 100):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    sys.exit(f"No free port between {start} and {start + 99}.")


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".md": "text/plain; charset=utf-8", ".css": "text/css; charset=utf-8",
                      ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8"}

    def log_message(self, *a):  # keep the terminal readable
        pass

    def end_headers(self):  # always the newest version of a page after an edit
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", default="screens", help="the pages folder (default: ./screens)")
    ap.add_argument("--port", type=int, help="exact port to use; default: first free from 8400")
    ap.add_argument("--open", action="store_true", help="open the address in the browser")
    a = ap.parse_args()
    folder = os.path.abspath(a.folder)
    if not os.path.isdir(folder):
        sys.exit(f"No folder at {folder}. Pass the folder that holds the pages.")
    port = a.port or free_port(8400)
    handler = functools.partial(Quiet, directory=folder)
    try:
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    except OSError:
        sys.exit(f"Port {port} is taken. Leave out --port to pick a free one.")
    url = f"http://127.0.0.1:{port}/"
    board = url + "pages.html" if os.path.exists(os.path.join(folder, "pages.html")) else None
    print(f"Showing {folder}\nOpen: {url}" + (f"\nEvery page: {board}" if board else "") + "\nStop: Ctrl+C", flush=True)
    if a.open:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
