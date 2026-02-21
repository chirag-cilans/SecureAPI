#!/usr/bin/env python3
"""
CORS Demo Server - Serves HTML from different ports to simulate different origins.

Usage:
    python cors_demo_server.py

Then open:
    - http://localhost:3000/cors_demo.html (ALLOWED origin - should work)
    - http://localhost:8080/cors_demo.html (NOT ALLOWED origin - CORS error)

Or serve from file:// (different origin) to see CORS blocking.
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

PORT_ALLOWED = 3000  # This origin is in CORS_ALLOWED_ORIGINS
PORT_DISALLOWED = 8080  # This origin is NOT allowed

BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "cors_demo.html"


class CORSDemoHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers for demo (optional - browser enforces CORS on API side)
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self):
        if self.path == "/" or self.path == "/cors_demo.html":
            self.path = "/cors_demo.html"
            return super().do_GET()
        else:
            self.send_error(404)


def run_server(port, name):
    """Run server on given port."""
    try:
        os.chdir(BASE_DIR)
        with socketserver.TCPServer(("", port), CORSDemoHandler) as httpd:
            print(f"\n{'='*60}")
            print(f"🌐 {name} Server running on port {port}")
            print(f"   Open: http://localhost:{port}/cors_demo.html")
            print(f"{'='*60}\n")
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98:  # Address already in use
            print(f"❌ Port {port} is already in use. Stop the other server first.")
        else:
            print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CORS Demo Server")
    parser.add_argument(
        "--port",
        type=int,
        default=PORT_ALLOWED,
        help=f"Port to run on (default: {PORT_ALLOWED} for allowed, or {PORT_DISALLOWED} for disallowed)",
    )
    parser.add_argument(
        "--disallowed",
        action="store_true",
        help=f"Run on port {PORT_DISALLOWED} (disallowed origin) instead",
    )

    args = parser.parse_args()

    if args.disallowed:
        port = PORT_DISALLOWED
        name = "Disallowed Origin"
    else:
        port = args.port
        name = "Allowed Origin" if port == PORT_ALLOWED else f"Port {port}"

    if not HTML_FILE.exists():
        print(f"❌ Error: {HTML_FILE} not found!")
        sys.exit(1)

    run_server(port, name)
