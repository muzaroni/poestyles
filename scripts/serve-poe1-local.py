"""Serve the local trade themes and bridge installer on loopback."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
PORT = 8765
LOCAL_THEME_ROOTS = {
    '/poe1-compact-local.user.css': (1, ('www.pathofexile.com', 'pathofexile.com')),
    '/poe2-compact-local.user.css': (2, ('pathofexile2.com',)),
}


class LocalFiles(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in LOCAL_THEME_ROOTS:
            game, hosts = LOCAL_THEME_ROOTS[self.path]
            source = (ROOT / 'poe-trade-compact.user.css').read_text(encoding='utf-8')
            source = re.sub(r'^@name\s+.*$', f'@name PoE {game} Trade Compact Dark (Local)', source, flags=re.M)
            namespace = 'local.poe-trade.compact.dev' if game == 1 else 'local.poe2-trade.compact.dev'
            source = re.sub(r'^@namespace\s+.*$', f'@namespace {namespace}', source, flags=re.M)
            source = re.sub(r'^@updateURL[^\n]*\n', '', source, flags=re.M)
            scopes = [
                scope
                for host in hosts
                for scope in (f'url("https://{host}/trade")', f'url-prefix("https://{host}/trade/")')
            ]
            source = re.sub(
                r'@-moz-document[^\{]+\{',
                '@-moz-document ' + ',\n               '.join(scopes) + ' {',
                source,
                count=1,
            )
            self.send_source(source, 'text/css')
        elif self.path == '/poe1-bridge-local.user.js':
            self.send_source("""// ==UserScript==
// @name         PoE 1 Trade Stylus Bridge (Local)
// @namespace    local.better-trading.compact.dev
// @version      1.2
// @match        https://www.pathofexile.com/trade
// @match        https://www.pathofexile.com/trade/*
// @match        https://pathofexile.com/trade
// @match        https://pathofexile.com/trade/*
// @match        https://pathofexile2.com/trade
// @match        https://pathofexile2.com/trade/*
// @run-at       document-idle
// @grant        GM_xmlhttpRequest
// @connect      127.0.0.1
// @sandbox      JavaScript
// @noframes
// ==/UserScript==

GM_xmlhttpRequest({
  method: 'GET',
  url: 'http://127.0.0.1:8765/bridge-source.js',
  onload(response) {
    if (response.status !== 200) {
      console.error('PoE 1 local bridge could not load:', response.status);
      return;
    }
    new Function(response.responseText)();
  },
  onerror(error) {
    console.error('PoE 1 local bridge server is unavailable:', error);
  },
});
""", 'text/javascript')
        elif self.path == '/bridge-source.js':
            source = (ROOT / 'better-trading-stylus-bridge.user.js').read_text(encoding='utf-8')
            self.send_source(source, 'text/javascript')
        else:
            self.send_error(404)

    def send_source(self, source, content_type):
        body = source.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', f'{content_type}; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', PORT), LocalFiles) as server:
        print(f'Local trade installers are available at http://127.0.0.1:{PORT}', flush=True)
        server.serve_forever()
