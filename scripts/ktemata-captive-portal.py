#!/usr/bin/env python3
"""Ktemata captive portal: send every HTTP client to the Kiwix library.

Installed as /usr/local/bin/ktemata-captive-portal and started by the ktemata-captive systemd
unit, this answers any request on port 80 with a 302 to the Kiwix UI on :8080. Together with the
dnsmasq catch-all (every name resolves to the access point) that makes phones, laptops and
e-readers open their "sign in to network" sheet and land on the library instead of an error page.

The redirect target is the address the request arrived on, so a changed --hotspot-addr needs no
reinstall: the same unit serves 10.10.10.1 or whatever the AP profile uses.
"""

import argparse
import http.server
import socket
import sys


class PortalHandler(http.server.BaseHTTPRequestHandler):
    # Target port and optional host override, set by main().
    target_port = 8080
    target_host = None

    def do_GET(self):
        self._redirect()

    def do_HEAD(self):
        self._redirect()

    def do_POST(self):
        self._redirect()

    def _redirect(self):
        host = self.target_host or self.connection.getsockname()[0]
        if host in ("0.0.0.0", "::", ""):
            host = "127.0.0.1"
        if ":" in host:                      # IPv6 literal
            host = "[%s]" % host
        location = "http://%s:%d/" % (host, self.target_port)
        body = (
            '<!doctype html><meta charset="utf-8"><title>Ktemata library</title>'
            '<p><a href="%s">Open the Ktemata library</a>' % location
        ).encode("utf-8")

        self.send_response(302)
        self.send_header("Location", location)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        # Every captive-portal probe is a separate request; do not hold connections open.
        self.send_header("Connection", "close")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Probes are periodic and uninteresting; keep the journal quiet.
        pass


class PortalServer(http.server.ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    parser = argparse.ArgumentParser(description="Ktemata captive portal")
    parser.add_argument("--listen-address", default="0.0.0.0",
                        help="address to bind (default: 0.0.0.0)")
    parser.add_argument("--listen-port", type=int, default=80,
                        help="port to answer on (default: 80)")
    parser.add_argument("--target-port", type=int, default=8080,
                        help="Kiwix port to redirect to (default: 8080)")
    parser.add_argument("--target-host", default=None,
                        help="redirect host (default: the address the request arrived on)")
    args = parser.parse_args()

    PortalHandler.target_port = args.target_port
    PortalHandler.target_host = args.target_host

    try:
        server = PortalServer((args.listen_address, args.listen_port), PortalHandler)
    except OSError as exc:
        print("ktemata-captive-portal: cannot listen on %s:%d: %s"
              % (args.listen_address, args.listen_port, exc), file=sys.stderr)
        return 1

    print("ktemata-captive-portal: %s:%d -> :%d"
          % (args.listen_address, args.listen_port, args.target_port), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
