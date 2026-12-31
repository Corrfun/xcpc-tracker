"""题单编辑。沿用 Markdown 正文和链接进度，手动难度与平台快照分开保存。"""
import json
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

import tracker_core as core

LEVELS = ('简单', '普通', '困难')
OVERRIDES = core.ROOT / '难度调整.json'
TABLE = '| 完成 | 题目 | 主要训练点 |\n| :---: | --- | --- |'
STALE = '题单已在别处修改，请刷新后再试。'


def difficulty(rating):
    return ('简单', '简单', '普通', '困难')[rating[2]-1] if rating else ''


def overrides(raw):
    values = json.loads(raw) if raw is not None else {}
    if not isinstance(values, dict) or any(v not in LEVELS for v in values.values()):
        raise ValueError('难度调整.json 格式有误，未覆盖。')
    return values


def field(data, key, limit, optional=False):
    value = data.get(key, '')
    if not isinstance(value, str) or len(value) > limit or len(value.splitlines()) > 1:
        raise ValueError('请使用单行文本并检查长度。')
    value = value.strip()
    if (not optional and not value) or '|' in value or any(ord(ch)<32 for ch in value):
        raise ValueError('请填写必填项，不能包含竖线或控制字符。')
    return value


def read(path):
    return path.read_bytes() if path.exists() else None


def replace(path, before, after):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write(after or b'')
    try:
        if read(path) != before:
            raise ValueError(STALE)
        if after is None:
            path.unlink()
        else:
            os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def commit(changes):
    applied = []
    try:
        for path, before, after in changes:
            if before != after:
                replace(path, before, after)
                applied.append((path, after, before))
    except Exception:
        for change in reversed(applied):
            replace(*change)
        raise


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2)+'\n').encode()


def update(data):
    mod, section, op = data['mod'], data['section'], data['op']
    path = core.ROOT / (core.MODULES[mod]+'.md')
    raw = path.read_bytes()
    nl = '\r\n' if b'\r\n' in raw else '\n'
    lines = raw.decode().splitlines(keepends=True)
    headings = [(i, name) for i, (name, heading) in enumerate(core.sections(lines)) if heading]
    hits = [i for i, name in headings if name == section]
    if len(hits) != 1:
        raise ValueError(STALE)
    start = hits[0]
    end = next((i for i, name in headings if i > start and
                (op != 'section' or ' › ' not in name)), len(lines))
    changes = []
    if op == 'section':
        name = field(data, 'name', 80)
        if ' › ' in section or '›' in name or name.startswith('#'):
            raise ValueError('请选择一级章节，小节名不能含 › 或以 # 开头。')
        if any(h == section+' › '+name for _, h in headings):
            raise ValueError('这个章节下已有同名小节。')
        intro = field(data, 'intro', 500, True)
        if intro.startswith(('#', '相关阅读')):
            raise ValueError('介绍不能以标题标记或相关阅读开头。')
        text = '### '+name+'\n\n'+(intro+'\n\n' if intro else '')+TABLE+'\n\n'
        lines.insert(end, ('' if not lines[end-1].strip() else (nl if lines[end-1].endswith('\n') else nl*2))+text.replace('\n', nl))
    else:
        title = field(data, 'title', 300)
        tip = field(data, 'tip', 1500, True)
        level = data['level']
        url = field(data, 'url', 2048)
        old = data.get('old') if op == 'edit' else None
        if op == 'edit' and not old:
            raise ValueError(STALE)
        if level not in LEVELS or '\\' in title or '](' in title:
            raise ValueError('请选择难度，题名不能含反斜线或 ](。')
        if not old or url != old['url']:
            parsed = urlsplit(url)
            if not (url.startswith('https://') and parsed.hostname and not parsed.username
                    and not re.search(r'[\s()<>\\]', url)):
                raise ValueError('请填写完整的 HTTPS 链接，括号请用 %28 和 %29。')
        rows = core.load()
        others = [r for r in rows if r[4] == url]
        ratings = core.difficulty()
        prior = read(OVERRIDES)
        levels = overrides(prior)
        known = levels.get(url, difficulty(ratings.get(url)))
        index = None
        mark = '☐'
        if old:
            prev = old['url']
            matches = [(i, m) for i in range(start+1, end) if (m:=core.ROW.fullmatch(lines[i].rstrip('\r\n'))) and m[3] == prev]
            if len(matches)!=1:
                raise ValueError(STALE)
            index, match = matches[0]
            mark = match[1]
            if (match[2].replace('\\',''), match[4], levels.get(prev, difficulty(ratings.get(prev)))) != (old['title'], old['tip'], old['level']):
                raise ValueError(STALE)
            if prev != url:
                if prev.startswith('../') or others or sum(r[4]==prev for r in rows)>1:
                    raise ValueError('本地题、共享链接或已收录的目标链接不能直接换址。')
                starfile = core.ROOT/'复做.json'
                stars_raw = read(starfile)
                stars = core.review()
                if prev in stars:
                    changes.append((starfile, stars_raw, encode(sorted((stars-{prev})|{url}))))
                levels.pop(prev, None)
        elif others:
            if any(r[:2] == (mod,section) for r in others):
                raise ValueError('本小节已收录该链接，请直接编辑。')
            mark = others[0][2]
            level = known or level
        if level != known:
            levels[url] = level
        if levels != overrides(prior):
            changes.append((OVERRIDES, prior, encode(levels)))
        label = title.replace('[',r'\[').replace(']',r'\]')
        if old and title == old['title']:
            label = match[2]
        row = f'| {mark} | [{label}]({url}) | {tip} |'
        if index is not None:
            lines[index] = row + (nl if lines[index].endswith('\n') else '')
        else:
            pos = end
            while pos > start+1 and not lines[pos-1].strip():
                pos -= 1
            prefix = '' if lines[pos-1].endswith('\n') else nl
            if not lines[pos-1].startswith('|'):
                prefix += nl+TABLE.replace('\n',nl)+nl
            lines.insert(pos, prefix+row+nl)
    changes.append((path, raw, ''.join(lines).encode()))
    commit(changes)
