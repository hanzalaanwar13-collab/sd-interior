#!/usr/bin/env python3
"""Preview the site on your own computer:  python preview.py   (Ctrl+C to stop)"""
import functools, http.server, os, webbrowser

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        found = super().translate_path(path)
        # Like Cloudflare: /about serves about.html
        if not os.path.exists(found) and os.path.isfile(found + '.html'):
            return found + '.html'
        return found

with http.server.ThreadingHTTPServer(('127.0.0.1', 8000), functools.partial(Handler, directory=SITE)) as server:
    print('Open http://localhost:8000  (Ctrl+C to stop)')
    webbrowser.open('http://localhost:8000')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
