"""题单编辑。沿用 Markdown 正文和链接进度，手动难度与平台快照分开保存。"""
import json
import hashlib
import os
import re
import tempfile
import secrets
from pathlib import Path
from urllib.parse import urlsplit

import tracker_core as core

LEVELS = ('简单', '普通', '困难')
OVERRIDES = core.ROOT / '难度调整.json'
TABLE = '| 完成 | 题目 | 主要训练点 |\n| :---: | --- | --- |'
STALE = '题单已在别处修改，请刷新后再试。'


def platform(url):
    if url.startswith('../Contest/'):
        return 'QOJ'
    return {'qoj.ac':'QOJ', 'codeforces.com':'CF', 'atcoder.jp':'AT',
            'www.luogu.com.cn':'LG'}.get(urlsplit(url).hostname)


def valid(kind, value):
    if kind == 'QOJ':
        return value in LEVELS
    if kind in ('AT','CF','LG') and type(value) is int:
        return 1 <= value <= 8 if kind == 'LG' else -9999 <= value <= 9999
    return False


def difficulty(url, ratings, levels):
    kind = platform(url)
    rating = ratings.get(url)
    if rating and rating[0] == kind and valid(kind, rating[1]):
        return rating[1]
    if valid(kind, levels.get(url)):
        return levels[url]
    if kind == 'QOJ' and rating:
        return ('简单', '简单', '普通', '困难')[rating[2]-1]
    return None


def overrides(raw):
    values = json.loads(raw) if raw is not None else {}
    # 兼容旧版在任意链接下写入的三档标记。仅 QOJ 继续显示这些标记。
    if not isinstance(values, dict) or any(v not in LEVELS and not valid(platform(u), v)
                                           for u, v in values.items()):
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


# 撤销只在本次进程中有效。每个文件均须仍为删除后的版本。
recent = {}


def undo(token):
    entry = recent.get(token)
    if not entry:
        raise ValueError('撤销已失效，请刷新题单。')
    url, mark, changes = entry
    if any(row[4] == url and row[2] != mark for row in core.load()):
        raise ValueError(STALE)
    commit(changes)
    del recent[token]


def arrange(data, path, raw, lines, start, end):
    rows = [(i, m) for i in range(start+1, end)
            if (m := core.ROW.fullmatch(lines[i].rstrip('\r\n')))]
    urls = [m[3] for _,m in rows]
    url = data['url']
    if urls.count(url) != 1:
        raise ValueError(STALE)
    pos = urls.index(url)
    index, match = rows[pos]
    changes = []
    if data['op'] == 'move':
        target = data['target']
        if target == url or urls.count(target) != 1 or type(data['after']) is not bool:
            raise ValueError(STALE)
        # 只移动表格数据，保留中间的空行、注释和原换行符。
        values = [m[0] for _,m in rows]
        item = values.pop(pos)
        urls.pop(pos)
        values.insert(urls.index(target)+int(data['after']), item)
        for (i, m), text in zip(rows, values):
            lines[i] = text + lines[i][len(m[0]):]
    else:
        if (match[2].replace('\\',''), match[4], match[1]=='☑') != (data['title'], data['tip'], data['done']):
            raise ValueError(STALE)
        del lines[index]
        if sum(r[4]==url for r in core.load()) == 1:
            starfile = core.ROOT/'复做.json'
            stars_raw = read(starfile)
            stars = core.review()
            if url in stars:
                changes.append((starfile, stars_raw, encode(sorted(stars-{url}))))
            prior = read(OVERRIDES)
            levels = overrides(prior)
            if url in levels:
                del levels[url]
                changes.append((OVERRIDES, prior, encode(levels)))
    changes.append((path, raw, ''.join(lines).encode()))
    commit(changes)
    if data['op'] == 'delete':
        token = secrets.token_urlsafe(16)
        recent.clear()
        recent[token] = (url, match[1], [(p, after, before) for p, before, after in reversed(changes)])
        return token



def outline(data):
    """按标题切块，编辑范围止于相关阅读、表格或下一标题。"""
    path = core.ROOT / (core.MODULES[data['mod']]+'.md')
    raw = path.read_bytes()
    rev = hashlib.sha256(raw).hexdigest()
    nl = '\r\n' if b'\r\n' in raw else '\n'
    lines = raw.decode().splitlines(keepends=True)
    starts = [(i, name) for i,(name,heading) in enumerate(core.sections(lines)) if heading]
    items, blocks, stack = [], [], []
    for idx, (start, section) in enumerate(starts):
        end = starts[idx+1][0] if idx+1 < len(starts) else len(lines)
        prefix, name = lines[start].rstrip('\r\n').split(' ',1)
        depth = len(prefix)-2
        if depth > len(stack):
            raise ValueError('请先补全缺失的上级标题。')
        stack = stack[:depth]
        parent = stack[-1] if stack else -1
        stack.append(idx)
        stop = next((i for i in range(start+1,end)
                     if lines[i].startswith(('|','相关阅读','#'))), end)
        intro = ''.join(lines[start+1:stop]).strip().replace('\r\n','\n')
        if depth == 0:
            name = re.sub(r'^\d+ +','',name)
        items.append(dict(id=idx,parent=parent,name=name,intro=intro,path=section))
        blocks.append((start,end,stop,prefix))
    if data['op']=='outline':
        return dict(items=items,rev=rev)
    if data.get('rev')!=rev:
        raise ValueError(STALE)
    order = data['items']
    if not items or sorted(x['id'] for x in order)!=list(range(len(items))):
        raise ValueError(STALE)
    parts = [''.join(lines[:starts[0][0]])]
    stack, seen, number = [], set(), 0
    for item in order:
        idx = item['id']
        old = items[idx]
        start,end,stop,prefix = blocks[idx]
        depth = len(prefix)-2
        stack = stack[:depth]
        if len(stack)!=depth or (stack[-1] if stack else -1)!=old['parent']:
            raise ValueError('只能在同一上级下调整顺序。')
        stack.append(idx)
        name = field(item,'name',100)
        key = (old['parent'],name)
        if key in seen or name.startswith('#') or '›' in name:
            raise ValueError('标题不能重复、以 # 开头或包含 ›。')
        seen.add(key)
        if not depth:
            number += 1
            name = f'{number:02} {name}'
        intro = item['intro'].strip().replace('\r\n','\n')
        if intro != old['intro']:
            if len(intro)>3000 or any(s.startswith(('#','|','相关阅读')) for s in intro.splitlines()):
                raise ValueError('介绍不能插入标题、表格或阅读链接。')
            intro = intro.replace('$','')
            body = nl + (intro.replace('\n',nl)+nl*2 if intro else '') + ''.join(lines[stop:end])
        else:
            body = ''.join(lines[start+1:end])
        block = prefix+' '+name+nl+body
        if len(parts)<len(order) and not block.endswith(nl*2):
            block = block.rstrip('\r\n')+nl*2
        parts.append(block)
    result = ''.join(parts)
    # 排序与改名不能增删题目、改勾选或拆开原来的表格。
    if sorted(core.ROW.findall(result)) != sorted(core.ROW.findall(raw.decode())):
        raise ValueError('题目行发生变化，未写入。')
    replace(path, raw, result.encode())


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
    if op in ('move', 'delete'):
        return arrange(data, path, raw, lines, start, end)
    if op == 'section':
        name = field(data, 'name', 80)
        if ' › ' in section or '›' in name or name.startswith('#'):
            raise ValueError('请选择一级章节，小节名不能含 › 或以 # 开头。')
        if any(h == section+' › '+name for _, h in headings):
            raise ValueError('这个章节下已有同名小节。')
        intro = field(data, 'intro', 500, True).replace('$','')
        if intro.startswith(('#', '相关阅读')):
            raise ValueError('介绍不能以标题标记或相关阅读开头。')
        text = '### '+name+'\n\n'+(intro+'\n\n' if intro else '')+TABLE+'\n\n'
        lines.insert(end, ('' if not lines[end-1].strip() else (nl if lines[end-1].endswith('\n') else nl*2))+text.replace('\n', nl))
    else:
        title = field(data, 'title', 300)
        tip = field(data, 'tip', 1500, True).replace('$','')
        level = data.get('level')
        url = field(data, 'url', 2048)
        old = data.get('old') if op == 'edit' else None
        if op == 'edit' and not old:
            raise ValueError(STALE)
        if '\\' in title or '](' in title:
            raise ValueError('题名不能含反斜线或 ](。')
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
        known = difficulty(url, ratings, levels)
        index = None
        mark = '☐'
        if old:
            prev = old['url']
            matches = [(i, m) for i in range(start+1, end) if (m:=core.ROW.fullmatch(lines[i].rstrip('\r\n'))) and m[3] == prev]
            if len(matches)!=1:
                raise ValueError(STALE)
            index, match = matches[0]
            mark = match[1]
            if (match[2].replace('\\',''), match[4], difficulty(prev, ratings, levels)) != (old['title'], old['tip'], old['level']):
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
            level = known if known is not None else level
        kind = platform(url)
        native = ratings.get(url)
        if native and native[0] == kind and valid(kind, native[1]):
            level = native[1]
        if level != known:
            if level is None and kind != 'QOJ':
                levels.pop(url, None)
            elif valid(kind, level):
                levels[url] = level
            else:
                raise ValueError('请按题目来源填写难度或分数。')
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
