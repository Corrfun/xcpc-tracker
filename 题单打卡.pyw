"""Local XCPC desktop launcher. All data stays on this machine."""
import json
import os
import secrets
import subprocess
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import tracker_core as core
import tracker_editor as editor

BASE = Path(__file__).resolve().parent
TOKEN = secrets.token_urlsafe(32)
LOCK = threading.Lock()
FILES = {'/themes.js': ('themes.js', 'text/javascript'), '/': ('index.html', 'text/html'), '/app.js': ('app.js', 'text/javascript'),
         '/app.css': ('app.css', 'text/css'), '/art.svg': ('art.svg', 'image/svg+xml')}


def snapshot(directory=None):
    core.prepare()
    readings = {}
    rows = core.load(readings=readings, directory=directory)
    levels = editor.overrides(editor.read(editor.OVERRIDES))
    nav = core.navigation(rows)
    rates, solutions, stars = core.difficulty(), core.editorials(), core.review()
    result = []
    for mod, section, mark, title, url, tip in rows:
        full, contest, ed, page = nav.get(url, (title, '', '', 0))
        solution = ed or solutions.get(url, '')
        if url.startswith('https://www.luogu.com.cn/') and rates.get(url, ('',))[0] != 'LG':
            rates.pop(url, None)
        result.append(dict(mod=mod, section=section, reading=readings.get((mod, section)), done=mark == '☑', title=title,
                           url=url, tip=tip, full=full, contest=contest, star=url in stars,
                           solution=solution + (f'#page={page}' if page and ed else ''),
                           level=editor.difficulty(url, rates, levels), rating=rates.get(url)))
    return result


def action(data):
    op = data['op']
    if op == 'outline':
        return editor.outline(data)
    if op in ('saveOutline', 'load', 'section', 'add', 'edit', 'move', 'delete', 'undo'):
        token = None
        if op == 'saveOutline':
            editor.outline(data)
        elif op == 'undo':
            editor.undo(data['token'])
        elif op != 'load':
            token = editor.update(data)
        directory = {}
        return dict(rows=snapshot(directory), directory=directory, undo=token)
    url = data['url']
    if op == 'open':
        row = next((r for r in snapshot() if r['url'] == url), None)
        key = data['key']
        if not row or key not in ('url', 'contest', 'solution') or not row[key]:
            raise ValueError('找不到对应链接，请刷新。')
        core.open_url(row[key].split('#problem-')[0])
        return {}
    if op not in ('done', 'star') or type(data.get('old')) is not bool:
        raise ValueError('操作无效')
    matches = [r for r in core.load() if r[4] == url]
    if not matches:
        raise ValueError('题单已变动，请刷新。')
    old = data['old']
    if op == 'done':
        before, after = ('☑', '☐') if old else ('☐', '☑')
        if not any(r[2] == before for r in matches):
            raise ValueError('题单已变动，请刷新。')
        core.save(url, before, after)
    else:
        core.star(url, old)
    return {}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, data, mime='application/json'):
        if not isinstance(data, bytes):
            data = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get('Host') != self.server.host or self.path not in FILES:
            return self.reply(404, {})
        name, mime = FILES[self.path]
        self.reply(200, (BASE / 'ui' / name).read_bytes(), mime)

    def do_POST(self):
        if (self.path != '/api' or self.headers.get('Host') != self.server.host
                or self.headers.get('Origin') != 'http://' + self.server.host
                or not secrets.compare_digest(self.headers.get('X-Session', ''), TOKEN)):
            return self.reply(403, {})
        self.server.last = time.monotonic()
        try:
            size = int(self.headers['Content-Length'])
            if not 0 < size < 1_048_576:
                raise ValueError('请求长度无效')
            data = json.loads(self.rfile.read(size))
            with LOCK:
                result = {} if data['op'] == 'ping' else action(data)
        except Exception as exc:
            return self.reply(400, {'error': str(exc)})
        self.reply(200, result)


def launch(url):
    if os.name == 'nt':
        for base in ('ProgramFiles(x86)', 'ProgramFiles', 'LOCALAPPDATA'):
            for exe in ('Microsoft/Edge/Application/msedge.exe', 'Google/Chrome/Application/chrome.exe'):
                path = Path(os.environ.get(base, '')) / exe
                if path.is_absolute() and path.is_file():
                    subprocess.Popen([str(path), '--app=' + url, '--window-size=1360,900'])
                    return
    webbrowser.open(url)


def main(opener=launch):
    with ThreadingHTTPServer(('127.0.0.1', 0), Handler) as server:
        server.host = '127.0.0.1:' + str(server.server_port)
        server.timeout = 2
        server.last = time.monotonic()
        opener('http://' + server.host + '/#' + TOKEN)
        while time.monotonic() - server.last < 240:
            server.handle_request()


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        if os.name == 'nt':
            import ctypes
            ctypes.windll.user32.MessageBoxW(None, str(exc), '启动失败', 0x10)
        raise
