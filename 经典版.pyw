"""双击运行。进度直接存入 data 目录的 Markdown 表格，按题目链接同步。"""
from pathlib import Path
import os
import json
import random
import shutil
import hashlib
import re
import tempfile
def enable_dpi():
    if os.name != 'nt':
        return
    import ctypes as ct
    # 在导入 Tk 前设置 DPI。旧系统回退到系统级缩放。
    try:
        user = ct.windll.user32
        if user.SetProcessDpiAwarenessContext(ct.c_void_p(-4)):
            return
        if user.SetThreadDpiAwarenessContext(ct.c_void_p(-4)):
            return
    except (AttributeError, OSError):
        pass
    try:
        ct.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        ct.windll.user32.SetProcessDPIAware()

if __name__ == '__main__':
    enable_dpi()

import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'data'
MODULES = {'数据结构':'数据结构题单', '字符串':'字符串题单', '数学':'数学题单', 'DP':'动态规划题单', '图论':'图论题单',
           '计算几何':'计算几何题单', '博弈论':'博弈论题单', '贪心':'贪心题单', '枚举优化':'枚举优化题单', 'Ad Hoc':'AdHoc题单'}
ROW = re.compile(r'^\| ([☐☑]) \| \[(.*?)\]\(([^)]+)\) \| (.*?) \|\r?$',re.M)

def load(folder=ROOT, readings=None):
    result = []
    for name, stem in MODULES.items():
        text = (folder/(stem+'.md')).read_bytes().decode('utf8')
        path = []
        section = ''
        for line in text.splitlines():
            h = re.match(r'^(#{2,4}) (.+)', line)
            if h:
                path = path[:len(h[1])-2] + [h[2]]
                section = ' › '.join(path)
            elif readings is not None and line.startswith('相关阅读'):
                link = re.fullmatch(r'相关阅读　\[([^]]+)\]\((https://[^\s()]+)\)', line)
                if link:
                    readings[name, section] = link.groups()
            m = ROW.fullmatch(line)
            if m:
                mark,title,url,tip = m.groups()
                result.append((name,section,mark,title.replace('\\',''),url,tip))
    return result

def save(url, old, new, folder=ROOT):
    pending = []
    for stem in MODULES.values():
        path = folder/(stem+'.md')
        data = path.read_bytes()
        text = data.decode('utf8')
        matches = [m for m in ROW.finditer(text) if m[3] == url]
        for m in matches[::-1]:
            if m[1] == old:
                text = text[:m.start(1)] + new + text[m.end(1):]
        if text.encode('utf8') != data:
            pending.append((path,data,text))
    if not pending:
        raise ValueError('题目已变动，请刷新后再试。')
    for path,data,text in pending:
        with tempfile.NamedTemporaryFile(dir=folder,delete=False) as f:
            tmp = Path(f.name)
            f.write(text.encode('utf8'))
        try:
            if path.read_bytes() != data:
                raise ValueError('文件已在其他窗口修改，请刷新后再试。')
            os.replace(tmp,path)
        finally:
            tmp.unlink(missing_ok=True)

# Upgrade an untouched previous edition while preserving checked rows.
PREVIOUS_EDITION = {
    "数据结构题单.md": "413644523cd3ebe9cd4501ec2fb24c77f35879c6f88a69d4371d9b5bafb0d045",
    "字符串题单.md": "e7bf2ced31531ec6497780d8d013f4b9e667ab5ecb71b05ac4c522f800b1a3c1",
    "数学题单.md": "5e8f5cc741d203c467825ffa6b2c46dc742a616a7d1c61fdcb9105ebf0b3ee3b",
    "动态规划题单.md": "ad1b336930b6615bf1c1d730f68b5b2db2726911b3bfd98096f6ce2db923ed6c",
    "图论题单.md": "ae6bb1cae59b6510475ffe95798954cf7a63b2ac15cb7a286e3a70d70b534f60",
    "计算几何题单.md": "f2a6021c91db3c902069a8b5e2fc06115d43fc762bbcace64b318a8f76c8f84e",
    "博弈论题单.md": "171056a09f77d0b46a94b07f393a87ed1902f37aef2e2bfc04ced4bf78af4138",
    "AdHoc题单.md": "944805dc9d5ccdcf58473e3085179e4ca87cc56b979e5a38b32b0993d338dd0b"
}

SPLIT_EDITION = {
    "数据结构题单.md": "a21fb197822f052e4e0f898e2042790132bf92f73053a9bae68a5bf8e13b8588",
    "AdHoc题单.md": "e17e0974ba3ab93d9c72e513e71b8cc5ff99e416ad6bab5ef2bcac12a281b67a"
}

TOPIC_EDITION = {
    "贪心题单.md": "e4bc1d73b23d315ad149cd93625247f48f4128828c10571c119ef929cd913c75",
    "数据结构题单.md": "d772023774ca268fe8500c81591c9a78c3f379f210bcf8cc27aaade8de75e2f3",
    "动态规划题单.md": "a0b900b3c9765c26f2f6966244bda3b32a18ea124c1e6e1051d5e96b6f761966",
    "图论题单.md": "18da4acdff251cf45f693aba7bafc792d8fe798f105d7a32b5bbc4f479edef6e",
    "AdHoc题单.md": "5689979415595e05ba7e7a03f93d9b7d432a267fe4cb8b036b56f8d011da98aa"
}

GRAPH_MATH_EDITION = {
    "图论题单.md": "95bf0f0f3c76adfd8baa5a477b4e7921314cf89f443aee4b40b81b3132f202d7",
    "数学题单.md": "4adbabacf57452baa10763ace6b33e0690eb8f8f07a3aa3fdfedbfb459891654",
    "动态规划题单.md": "d79691cd16f73580fdc6d0d2f96efe5b861498c26c4eb9942554f4fc66e1b61c"
}

NUMBER_THEORY_EDITION = {"数学题单.md": "47594a88d002ecbb7fa2048a69d209140f0c21c54dde54d0f651190122559db5"}

ENUM_EDITION = {
    "数据结构题单.md": "d306cc1077e6e388b4ced34481a63c1484cf4df1f07ddd6087a7259907b8e588",
    "动态规划题单.md": "4a5a52cbdc5c84c74e7db7358b58fedff529abc6704e1b5062a37aa485429a21"
}
MAP_EDITION = {
    "AdHoc题单.md": "02a279ae030b2e78f1b38734006ab420b069cd019b813fedfecf4a9a45a3741f",
    "动态规划题单.md": "4bdf988a2c4394fed29cc41a21fdf0dbad4c5dfc236a75cf4bec29e9c516f860",
    "博弈论题单.md": "aeb0aacd5d9c54cc3352bf610646669537301f49e2df4b460dd9a23752803f1f",
    "图论题单.md": "2a6eb3a848fa1ae5c60408e3b862ebb0e3a37cf5774968ecba7f79e9bd604c08",
    "字符串题单.md": "c00f02dfb72b46c85d39288fae8227b87dea659d9fae1a733c0600aed05ee942",
    "数学题单.md": "b25186712c62959bc4393cba36b132a17d3bea195aeb6332b34c6c5874047edc",
    "数据结构题单.md": "1357ef1048ea46685928df3a59467a637a178f139507509bb68d2c969bf92f28",
    "枚举优化题单.md": "b3460d17a7b5a943f9318748c190b544c99f76fb4c691a6923025e71bfa9bf44",
    "计算几何题单.md": "aea9d3ab36dbac40ca936f75a9ec1732c7482bda8c1a33339a5dd14d1c845ce0",
    "贪心题单.md": "82068f97c6ba24b6b530b7e5700b054b18269184d9f5a92712323b037111bc95"
}
HIERARCHY_EDITION = {
    "数据结构题单.md": "3a54acd5cf22d58341e23b48bf925cc526d1bda947e33e041af8fc2ff34a18dc",
    "字符串题单.md": "e32d5d442f1a6f2dac15b449f00b6236281c495c1dc7de981bcf5fa2c2dc9fdc",
    "数学题单.md": "235fb34fb4b5f904b77d1901d92cb6d6957fdb741fa92a3269531e0929c69ec7",
    "动态规划题单.md": "af52c969c5fc751a6d50382addcc10d19b56adde545da807d808c8dc07dda595",
    "图论题单.md": "0358c744a2f41fa39729762d4866476219078b26064a2f3241b24968b163042f",
    "计算几何题单.md": "aea9d3ab36dbac40ca936f75a9ec1732c7482bda8c1a33339a5dd14d1c845ce0",
    "贪心题单.md": "82068f97c6ba24b6b530b7e5700b054b18269184d9f5a92712323b037111bc95",
    "枚举优化题单.md": "b3460d17a7b5a943f9318748c190b544c99f76fb4c691a6923025e71bfa9bf44",
    "AdHoc题单.md": "02a279ae030b2e78f1b38734006ab420b069cd019b813fedfecf4a9a45a3741f"
}
RECENT_EDITION = {
    "数据结构题单.md": "846be57ed8cb0493f5e950e1065027968f45df2fc50cba5c24b7f0055e02b09d",
    "字符串题单.md": "a735977311c096db513a908c894112fd6b330dedf1c85afd03ca06202c9f1467",
    "数学题单.md": "a994e006a30080ee0e883f0aeb5ef4ad685f0ae9f720f1c0642928712eb88530",
    "动态规划题单.md": "b7f324c3c8e99345f9c89514e049ccf0974e03def5956857919e8a13e3aeba35",
    "图论题单.md": "5455381a788808a03dd34d902bf8f9b9b13044b4dee8f1eb4a95f5090054ad4b",
    "计算几何题单.md": "12e6f3c517974fd337f92ca1a7b3f627ba06400f5e9b269c412c259e2734525c",
    "博弈论题单.md": "aeb0aacd5d9c54cc3352bf610646669537301f49e2df4b460dd9a23752803f1f",
    "贪心题单.md": "422a03ad668c8a1fd9ed5213c00c4f7eb92ce87f9f9f7d2602bbce56ffd12545",
    "枚举优化题单.md": "aaa51433e7e11b72c665f62b5dc18a55744f7f9b64787c32e369cf21efda8e05",
    "AdHoc题单.md": "35f2e3136ab8c6ebf2b2174d266537a5f0149bccd8800115910639207d8d4cd0"
}
ARC_EDITION = {
    "AdHoc题单.md": "3f0d82260c5aeeb293aaa92e45aa4b28bfca31b56838c74cf38973f3409857ca",
    "动态规划题单.md": "c2d21d01bb209c9657f1fa5b782ebc1cac61226f04984accf1e7ef08bc1602ae",
    "博弈论题单.md": "8357ebbf33efe1ffbc3c1f55a2923ba22b5e3ebc402cb381e48851f25cabd4c3",
    "图论题单.md": "791eee21b5aafef844b80de598d98a144d7c6a9c6c52087e99aae696a70d70a9",
    "字符串题单.md": "0e991a6d54a121d7a00f5795413e1db17ecbe39deea11bf5f721d93f89ce91ba",
    "数学题单.md": "95fda1a70c25f8eae50bcc20d118ed19e5e4a850487ef1a38b9a14b6677c6421",
    "数据结构题单.md": "3c3529818e76fdfff4e66788f9e6c627d7a67876910f910c2a1fda79955ae373",
    "枚举优化题单.md": "85ea156e1f13b7672b97ac1fad2f59a43cb1c6d906ef159c6bccff530d1d8298",
    "计算几何题单.md": "d71aa757ae927e2a3a774619462eecbf9d13f58ee20ee8ac4bc0d4a2a7536229",
    "贪心题单.md": "732c74268723f5fb66c8246d5a5bb9329b78fb33aaded9dcc9ab60fa4d70bab7"
}
READING_EDITION = {
    "数据结构题单.md": "be721f2831954067466724b72ec772f4cb6e029f59366c1b22cac92049ade331",
    "字符串题单.md": "fcaf7854370ccfa5079d89987aa8417db3d43e30b3b54572de4908a72faabf4c",
    "数学题单.md": "f0a4ac394fdb46a49175ba5e9195c0b578789ee3519acfa29ca7b6e46388a01b",
    "动态规划题单.md": "89b699f890cd5b07d15e06ddbcbcbc366850db27d1e21ed2f8d3343a4314bee7",
    "图论题单.md": "a5b713255369f5b2eb4b39833893d3a2cee0f7c605ee5307732f17aeffbe0229",
    "计算几何题单.md": "0da41717eda534e40d87ec85d852e021c07d10f2c61c06147d5a5bc2a8461cf2",
    "博弈论题单.md": "5d686e840e57117843ded76089b51b336178f9dadea3206464fffb152978d00b",
    "贪心题单.md": "b9e26bd8ebb4736b49364dcea02dd84b86f70231894e4737dd510e450bfe68c2",
    "枚举优化题单.md": "547e8a320c48e6fd5547e3f9e54c80a801f39e76c6b2381e678fce7efc707d3f",
    "AdHoc题单.md": "c210dbff480d8d1ea85ddf55c694f8b93d372e3adc948d412623dbe0ce1a81ea"
}
REPLACEMENTS = {
    "https://judge.yosupo.jp/problem/static_range_count_distinct": "https://www.luogu.com.cn/problem/P1972",
    "https://judge.yosupo.jp/problem/range_kth_smallest": "https://www.luogu.com.cn/problem/P3834",
    "https://judge.yosupo.jp/problem/persistent_unionfind": "https://www.luogu.com.cn/problem/P3402"
}
EDITIONS = (PREVIOUS_EDITION, SPLIT_EDITION, TOPIC_EDITION, GRAPH_MATH_EDITION, NUMBER_THEORY_EDITION, ENUM_EDITION, MAP_EDITION, HIERARCHY_EDITION, RECENT_EDITION, ARC_EDITION, READING_EDITION)

def upgrade_lists():
    # 跨专题移动题目时，在替换任何文件前收集全部打卡。
    done = {m[3] for stem in MODULES.values() if (ROOT / (stem + '.md')).exists()
            for m in ROW.finditer((ROOT / (stem + '.md')).read_text('utf8')) if m[1] == '☑'}
    done.update(new for old,new in REPLACEMENTS.items() if old in done)
    for filename in set().union(*EDITIONS):
        path = ROOT / filename
        if not path.is_file():
            continue
        original = path.read_bytes()
        text = original.decode('utf-8-sig').replace('\r\n', '\n')
        template = ROW.sub(lambda m: m[0].replace('☑', '☐', 1), text)
        if hashlib.sha256(template.encode('utf8')).hexdigest() not in (version.get(filename) for version in EDITIONS):
            continue
        fresh = (BASE / 'examples' / filename).read_text('utf8')
        updated = ROW.sub(lambda m: m[0].replace('☐', '☑', 1) if m[3] in done else m[0], fresh)
        with tempfile.NamedTemporaryFile(dir=ROOT, delete=False) as f:
            tmp = Path(f.name)
            f.write(updated.encode('utf8'))
        try:
            if path.read_bytes() == original:
                os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def prepare():
    ROOT.mkdir(exist_ok=True)
    missing = [path for path in (BASE / 'examples').iterdir()
               if path.suffix in ('.json', '.md') and not (ROOT / path.name).exists()]
    if not missing:
        upgrade_lists()
        return
    done = {m[3] for stem in MODULES.values() if (ROOT / (stem + '.md')).exists()
            for m in ROW.finditer((ROOT / (stem + '.md')).read_text('utf8')) if m[1] == '☑'}
    for path in missing:
        target = ROOT / path.name
        if path.suffix == '.md' and done:
            text = ROW.sub(lambda m: m[0].replace('☐', '☑', 1) if m[3] in done else m[0],
                           path.read_text('utf8'))
            target.write_text(text, encoding='utf8')
        else:
            shutil.copyfile(path, target)
    # Read completed links before removing rows that moved to the new list.
    upgrade_lists()


def navigation(rows):
    result = {}
    for _, _, _, title, url, _ in rows:
        cf = re.fullmatch(r'https://codeforces\.com/problemset/problem/([0-9]+)/[A-Za-z0-9]+', url)
        at = re.fullmatch(r'(https://atcoder\.jp/contests/[a-z0-9_]+)/tasks/[a-z0-9_]+', url)
        if url.startswith('https://qoj.ac/contest/'):
            result[url] = (title, url.split('#')[0].split('/problem/')[0], '', 0)
        elif cf:
            result[url] = (title, 'https://codeforces.com/contest/' + cf[1], '', 0)
        elif at:
            result[url] = (title, at[1], '', 0)
    return result


def review(folder=ROOT):
    path=folder/'复做.json'
    if not path.exists():return set()
    items=json.loads(path.read_text('utf8'))
    if not isinstance(items,list) or any(not isinstance(s,str) for s in items):
        raise ValueError('复做.json 格式不正确，未覆盖。')
    stars = set(items)
    if stars.intersection(REPLACEMENTS):
        active = {r[4] for r in load(folder)}
        for old, new in REPLACEMENTS.items():
            if old in stars and old not in active and new in active:
                stars.remove(old)
                stars.add(new)
    return stars


def star(url,expected,folder=ROOT):
    path=folder/'复做.json'
    old=path.read_bytes() if path.exists() else None
    items=review(folder)
    if (url in items)!=expected:
        raise ValueError('复做列表有变化，请刷新。')
    items.symmetric_difference_update({url})
    with tempfile.NamedTemporaryFile(dir=folder,delete=False) as f:
        tmp=Path(f.name)
        f.write((json.dumps(sorted(items),ensure_ascii=False,indent=2)+'\n').encode('utf8'))
    try:
        if (path.read_bytes() if path.exists() else None)!=old:
            raise ValueError('复做列表有变化，请刷新。')
        os.replace(tmp,path)
    finally:tmp.unlink(missing_ok=True)

def open_url(url):
    if url.startswith('https://'):
        webbrowser.open(url)
    elif url.startswith('../Contest/'):
        raw,_,page=url.partition('#')
        path=(ROOT/raw).resolve()
        if ROOT.parent/'Contest' not in path.parents or path.suffix not in ('.pdf','.md','.zip'):
            raise ValueError('不支持的题目路径')
        if not path.is_file():raise FileNotFoundError(path)
        if path.suffix=='.zip':webbrowser.open(path.parent.as_uri())
        else:webbrowser.open(path.as_uri()+('#'+page if page else ''))
    else:raise ValueError('无法打开此地址')

def filtered(data,nav,stars,mod,query,mode,only_local,blind):
    # 正常浏览保留同题的不同训练点，盲练只抽一次。
    seen=set()
    for i,(m,section,mark,title,url,tip) in enumerate(data):
        if mod!='全部' and mod!=m:continue
        if mode=='未完成' and mark=='☑':continue
        if mode=='已完成' and mark!='☑':continue
        if mode=='复做' and url not in stars:continue
        if only_local and not url.startswith(('../Contest/', 'https://qoj.ac/contest/')) and not re.search(r'ICPC|CCPC|UCup', title, re.I):continue
        if blind and url in seen:continue
        full=nav.get(url,('',))[0]
        text=' '.join([title,full,url]+([] if blind else [section,tip,m])).casefold()
        if any(term not in text for term in query.casefold().split()):continue
        seen.add(url)
        yield i

LEVELS = ('全部难度', '巩固', '主练', '进阶', '挑战', '未分级')
def difficulty(folder=ROOT):
    try:
        raw=json.loads((folder/'难度.json').read_text('utf8'))
        # 使用新版随包洛谷评级，兼容旧版 data 中的估档。
        bundled = json.loads((BASE/'examples/难度.json').read_text('utf8'))
        for url, value in bundled.items():
            if url not in raw or (value[0] == 'LG' and raw[url][:1] == ['估']):
                raw[url] = value
        return {url:tuple(v) for url,v in raw.items()
                if isinstance(v,list) and len(v)>=3 and v[0] in ('CF','AT','估','LG')
                and isinstance(v[2],int) and 1<=v[2]<=4}
    except (AttributeError,OSError,ValueError):
        return {}

def editorials(folder=ROOT):
    try:
        raw=json.loads((BASE/'examples/外站题解.json').read_text('utf8'))
        raw.update(json.loads((folder/'外站题解.json').read_text('utf8')))
        return {k:v for k,v in raw.items() if isinstance(v,str) and
                re.fullmatch(r'https://(?:atcoder\.jp/contests/[a-z0-9_]+/editorial(?:/\d+)?|www\.luogu\.com\.cn/problem/solution/P\d+|codeforces\.com/blog/entry/\d+)',v)}
    except (OSError,ValueError,AttributeError):
        return {}

def level_text(value, verbose=False):
    src,score,idx=value[:3]
    if not src:return '未分级'
    if src=='LG':
        name = ('暂无评定','入门','普及-','普及','普及+/提高-','提高','提高+/省选-','省选/NOI-','NOI/NOI+/CTS')[score]
        return ('洛谷 · ' if verbose else '') + name
    if src=='估':return ('训练估档 · ' if verbose else '估 · ')+LEVELS[idx]
    if verbose:
        return ('Codeforces' if src=='CF' else 'AtCoder Problems 估值')+f' {score} · {LEVELS[idx]}'
    return f'{src} {score} · {LEVELS[idx]}'

def main():
    app=tk.Tk()
    app.title('XCPC  ·  题单打卡')
    app.configure(bg='#f3f6f9')
    unit=app.winfo_fpixels('1i')/96
    if os.name=='nt':
        try:
            import ctypes
            unit=ctypes.windll.user32.GetDpiForWindow(app.winfo_id())/96 or unit
        except (AttributeError,OSError):
            pass
    app.tk.call('tk','scaling',96*unit/72)
    def px(n):return max(1,round(n*unit))
    sw,sh=app.winfo_screenwidth(),app.winfo_screenheight()
    app.geometry(f'{min(px(1260),sw-px(46))}x{min(px(790),sh-px(110))}')
    app.minsize(min(px(950),sw-px(50)),min(px(520),sh-px(110)))
    face='Microsoft YaHei UI' if os.name=='nt' else 'sans-serif'
    bg='#f3f6f9'
    navy='#142c42'
    teal='#087b71'
    ink='#20364a'
    muted='#50667b'
    style=ttk.Style(app)
    style.theme_use('clam')
    def font(n,bold=False):return (face,-px(n),'bold' if bold else 'normal')
    app.option_add('*TCombobox*Listbox.font',font(14))
    style.configure('.',font=font(14),foreground=ink,background=bg)
    style.configure('TFrame',background=bg)
    style.configure('TLabel',background=bg,foreground=muted)
    style.configure('TButton',background='white',bordercolor='#cedbe3',lightcolor='white',
                    darkcolor='white',padding=(px(12),px(6)),width=0,focuscolor='#89bdb8')
    style.map('TButton',background=[('disabled','#edf1f5'),('active','#e0f2f0')],
              foreground=[('disabled','#748699'),('active',teal)])
    style.configure('Main.TButton',background=teal,foreground='white',font=font(14,True),
                    lightcolor=teal,darkcolor=teal,bordercolor=teal)
    style.map('Main.TButton',background=[('active','#07635d')],foreground=[('active','white')])
    style.configure('TCheckbutton',background=bg,indicatorsize=px(15),indicatorcolor='white')
    style.map('TCheckbutton',background=[('active',bg)],indicatorcolor=[('selected',teal)])
    for key in ('TCombobox','TEntry'):
        style.configure(key,padding=px(6),arrowsize=px(15),bordercolor='#c6d5e0',fieldbackground='white')
        style.map(key,fieldbackground=[('readonly','white')],bordercolor=[('focus',teal)])
    style.configure('Vertical.TScrollbar',arrowsize=px(14),background='#c3d1df',troughcolor=bg)
    style.configure('Treeview',background='white',fieldbackground='white',borderwidth=0,
                    foreground=ink,bordercolor='#dce5ec',rowheight=px(36),font=font(14))
    style.configure('Treeview.Heading',font=font(13,True),background='#e4ebf2',foreground=muted,
                    borderwidth=0,padding=(px(4),px(8)),relief='flat')
    style.map('Treeview',background=[('selected','#cce6ff')],foreground=[('selected','#113353')])
    style.configure('Horizontal.TProgressbar',troughcolor='#345065',background='#53d5b7',
                    borderwidth=0,lightcolor='#53d5b7',darkcolor='#53d5b7',thickness=px(6))
    mod=tk.StringVar(value='数据结构')
    mode=tk.StringVar(value='全部进度')
    level=tk.StringVar(value=LEVELS[0])
    platform=tk.StringVar(value='全部来源')
    query=tk.StringVar()
    local=tk.BooleanVar()
    blind=tk.BooleanVar()
    status=tk.StringVar()
    detail=tk.StringVar()
    data=[]
    nav={}
    rates={}
    online={}
    unknown=('',None,5)
    stars=set()
    shown={}
    history=set()
    rng=random.Random()
    head=tk.Frame(app,bg=navy,padx=px(20),pady=px(12))
    head.pack(fill='x')
    tk.Label(head,text='XCPC',font=('Segoe UI',-px(22),'bold'),fg='#64dfc4',bg=navy).pack(side='left')
    tk.Label(head,text='题单打卡',font=font(19,True),fg='white',bg=navy).pack(side='left',padx=px(12))
    progress=ttk.Progressbar(head,length=px(142),maximum=100)
    progress.pack(side='right')
    tk.Label(head,textvariable=status,font=font(14),fg='#ebf5ff',bg=navy).pack(side='right',padx=px(15))
    bar=ttk.Frame(app,padding=(px(16),px(13),px(16),px(5)))
    bar.pack(fill='x')
    def choice(var,values,width):
        w=ttk.Combobox(bar,textvariable=var,values=values,width=width,state='readonly',font=font(14))
        w.pack(side='left',padx=(0,px(9)))
        return w
    choice(mod,['全部',*MODULES],10)
    choice(mode,['全部进度','未完成','已完成','复做'],10)
    choice(level,LEVELS,10)
    choice(platform,['全部来源','Codeforces','AtCoder','洛谷','QOJ','其他'],12)
    ttk.Button(bar,text='刷新',command=lambda:reload_data(True)).pack(side='right')
    for text,var in [('盲练',blind),('赛场真题',local)]:
        ttk.Checkbutton(bar,text=text,variable=var).pack(side='right',padx=px(8))
    ttk.Label(bar,text='搜索').pack(side='left',padx=px(6))
    entry=ttk.Entry(bar,textvariable=query,width=12,font=font(14))
    entry.pack(side='left',fill='x',expand=True,padx=(0,px(6)))
    actions=ttk.Frame(app,padding=(px(16),px(5),px(16),px(12)))
    actions.pack(fill='x')
    def button(text,command):
        w=ttk.Button(actions,text=text,command=command)
        w.pack(side='left',padx=(0,px(7)))
        return w
    button('随机抽题',lambda:draw()).configure(style='Main.TButton')
    statement=button('打开题面',lambda:visit('task'))
    submit=button('比赛入口',lambda:visit('source'))
    reveal=button('看训练点',lambda:details(True))
    solution=button('看题解',lambda:visit('solution'))
    again=button('加入复做',lambda:toggle(True))
    zoom=tk.IntVar(value=15)
    def resize(delta):
        val=min(20,max(13,zoom.get()+delta))
        zoom.set(val)
        style.configure('Treeview',rowheight=px(val+21),font=font(val))
        tree.tag_configure('section',font=font(val,True))
        foot.configure(font=font(val-1))
        for key,w in [('mark',60),('star',60),('title',450),('rate',152),('tip',530)]:
            tree.column(key,minwidth=px(w*val/15 if key in ('mark','star','rate') else w*.68*val/15))
        tree.column('rate',width=px(152*val/15))
        if delta:app.after_idle(follow_selection)
    ttk.Button(actions,text='A＋',command=lambda:resize(1)).pack(side='right')
    ttk.Button(actions,text='A−',command=lambda:resize(-1)).pack(side='right',padx=px(6))
    ttk.Label(actions,text='空格打卡   /   双击题名打开').pack(side='right',padx=px(10))
    foot=ttk.Label(app,textvariable=detail,padding=(px(20),px(11)),foreground=ink,
                   font=font(14),wraplength=px(1000),anchor='w',justify='left')
    foot.pack(side='bottom',fill='x')
    foot.bind('<Configure>',lambda e:foot.configure(wraplength=max(px(160),e.width-px(44))))
    panel=ttk.Frame(app,padding=(px(16),0))
    panel.pack(fill='both',expand=True)
    tree=ttk.Treeview(panel,columns=('mark','star','title','rate','tip'),show='headings',selectmode='browse')
    for col,label,w in [('mark','完成',60),('star','复做',60),('title','题目',390),('rate','难度',152),('tip','训练点',540)]:
        anchor='w' if col in ('title','tip') else 'center'
        tree.heading(col,text=label,anchor=anchor)
        tree.column(col,width=px(w),anchor=anchor,stretch=anchor=='w')
    tree.tag_configure('section',background='#dcefe9',foreground='#12594f')
    tree.tag_configure('done',foreground='#167261')
    tree.tag_configure('alt',background='#f6f9fc')
    resize(0)
    scroll=ttk.Scrollbar(panel,command=tree.yview)
    scroll.pack(side='right',fill='y')
    across=ttk.Scrollbar(panel,orient='horizontal',command=tree.xview)
    def scroll_x(start,end):
        across.set(start,end)
        if float(end)-float(start)<0.9999:
            if not across.winfo_manager():across.pack(side='bottom',fill='x',before=tree)
        elif across.winfo_manager():across.pack_forget()
    tree.configure(yscrollcommand=scroll.set,xscrollcommand=scroll_x)
    tree.pack(fill='both',expand=True)

    def selection():
        return shown.get(tree.focus()) if tree.focus() in tree.selection() else None

    def follow_selection(*_):
        iid=tree.focus()
        if iid in shown and iid in tree.selection():
            tree.see(iid)

    def details(show=False):
        row=selection()
        for w in (statement,submit,reveal,solution,again):w.config(state='disabled')
        again.config(text='加入复做')
        submit.config(text='比赛入口')
        solution.config(text='看题解')
        if not row:
            detail.set('盲练隐藏分组和提示，按题目链接去重。' if blind.get() else
                       '空格打卡，双击题名打开题面。CF 为官方分，AT 为 AtCoder Problems 估值，估为训练分档。')
            return
        m,sec,mark,title,url,tip=row
        full,source,ed,num=nav.get(url,('', '', '',0))
        statement.config(state='normal')
        again.config(state='normal',text='移出复做' if url in stars else '加入复做')
        submit.config(text='提交入口' if '/problem/' in source else '比赛入口',state='normal' if source else 'disabled')
        reveal.config(state='normal' if blind.get() else 'disabled')
        ed=ed or online.get(url,'')
        label=('题解 · '+str(num)+' 页' if num else '题解目录' if ed.endswith('.zip')
               else '比赛题解' if ed.startswith('https://codeforces.com/') else '在线题解'
               if ed.startswith('https://') else '整卷题解' if ed else '暂无题解')
        solution.config(text=label,state='normal' if ed else 'disabled')
        rating=level_text(rates.get(url,unknown),True)
        if '新增' in rates.get(url,unknown)[3:]:rating+=' · 新增'
        detail.set((full or title) if blind.get() and not show else f'{full or title}    ·    {rating}    /    {m}  {sec}\n{tip}')

    def render(*_,keep=False):
        selected=selection()
        pos=tree.yview()[0]
        old_order={key:i for i,key in enumerate(shown)}
        shown.clear()
        tree.delete(*tree.get_children())
        tree.config(displaycolumns=('mark','star','title') if blind.get() else '#all')
        terms=query.get().split()
        recent='新增' in terms
        if recent:terms.remove('新增')
        ids=list(filtered(data,nav,stars,mod.get(),' '.join(terms),mode.get(),local.get(),blind.get()))
        hosts={'Codeforces':'https://codeforces.com/', 'AtCoder':'https://atcoder.jp/', '洛谷':'https://www.luogu.com.cn/', 'QOJ':'https://qoj.ac/'}
        if platform.get()=='其他':
            ids=[i for i in ids if not data[i][4].startswith(tuple(hosts.values()))]
        elif platform.get() in hosts:
            ids=[i for i in ids if data[i][4].startswith(hosts[platform.get()])]
        if recent:
            ids=[i for i in ids if '新增' in rates.get(data[i][4],unknown)[3:]]
        if level.get()!=LEVELS[0]:
            ids=[i for i in ids if LEVELS[rates.get(data[i][4],unknown)[2]]==level.get()]
        if blind.get():
            if keep:ids.sort(key=lambda i:old_order.get('r'+str(i),len(data)))
            else:rng.shuffle(ids)
        prev=None
        focus=None
        counts={}
        for i in ids:
            m,sec,mark,title,url,tip=data[i]
            counts[url]=mark
            if not blind.get() and prev!=(m,sec):
                tree.insert('','end',values=('','',(m+' · ' if mod.get()=='全部' else '')+sec,''),tags=('section',))
                prev=(m,sec)
            iid='r'+str(i)
            shown[iid]=data[i]
            if keep and selected and selected[:2]==(m,sec) and selected[4]==url:focus=iid
            label=nav.get(url,(title,))[0] if blind.get() else title
            tree.insert('','end',iid=iid,values=(mark,'★' if url in stars else '☆',label,'' if blind.get() else level_text(rates.get(url,unknown)),'' if blind.get() else tip),
                        tags=(('done',) if mark=='☑' else ())+ (('alt',) if len(shown)%2==0 else ()))
        if not ids:tree.insert('', 'end',values=('', '', '没有匹配的题目，请调整筛选条件。','',''))
        tree.yview_moveto(pos if keep else 0)
        if focus:
            tree.focus(focus)
            tree.selection_set(focus)
        progress['value']=100*sum(v=='☑' for v in counts.values())/max(1,len(counts))
        status.set(f'已通过  {sum(v=="☑" for v in counts.values())}/{len(counts)} 题')
        details()

    def reload_data(keep=False):
        try:
            prepare()
            fresh=load()
            review_list=review()
            info=navigation(fresh)
        except Exception as exc:
            messagebox.showerror('读取失败',str(exc))
            return
        rates.clear()
        rates.update(difficulty())
        online.clear()
        online.update(editorials())
        data[:]=fresh
        stars.clear()
        stars.update(review_list)
        nav.clear()
        nav.update(info)
        render(keep=keep)

    def visit(kind):
        row=selection()
        if not row:return
        url=row[4]
        _,source,ed,num=nav.get(url,('','','',0))
        if kind=='source':url=source
        if kind=='solution':url=(ed or online.get(url,''))+(f'#page={num}' if num else '')
        if not url:return
        try:open_url(url.split('#problem-')[0])
        except Exception as exc:messagebox.showerror('打开失败',str(exc))

    def toggle(is_star=False):
        row=selection()
        if not row:return
        _,_,mark,_,url,_=row
        try:
            if is_star:star(url,url in stars)
            else:save(url,mark,'☑' if mark=='☐' else '☐')
        except Exception as exc:messagebox.showerror('写入失败',str(exc))
        reload_data(True)

    def draw():
        pool={row[4]:iid for iid,row in shown.items() if row[2]=='☐' or mode.get() in ('已完成','复做')}
        if not pool:
            detail.set('当前没有可抽的题。检查筛选条件，或切换到已完成、复做。')
            return
        choices=set(pool)-history
        if not choices:
            history.difference_update(pool)
            choices=set(pool)
        url=rng.choice(sorted(choices))
        history.add(url)
        iid=pool[url]
        tree.selection_set(iid)
        tree.focus(iid)
        tree.see(iid)
        tree.focus_set()
        details()
        app.after_idle(follow_selection)

    def click(e):
        iid=tree.identify_row(e.y)
        col=tree.identify_column(e.x)
        if iid in shown and col in ('#1','#2'):
            tree.focus(iid)
            tree.selection_set(iid)
            toggle(col=='#2')
    def double(e):
        if tree.identify_column(e.x)=='#3' and tree.identify_row(e.y) in shown:visit('task')
    tree.bind('<Configure>',lambda e:app.after_idle(follow_selection))
    tree.bind('<ButtonRelease-1>',click)
    tree.bind('<Double-1>',double)
    tree.bind('<Motion>',lambda e:tree.configure(cursor='hand2' if
        tree.identify_row(e.y) in shown and tree.identify_column(e.x) in ('#1','#2','#3') else ''))
    tree.bind('<<TreeviewSelect>>',lambda e:details())
    tree.bind('<space>',lambda e:toggle())
    tree.bind('<Return>',lambda e:visit('task'))
    app.bind('<Control-f>',lambda e:entry.focus_set())
    for var in (local,platform):var.trace_add('write',render)
    for var in (mod,query,mode,blind,level):var.trace_add('write',render)
    app.bind('<Control-equal>',lambda e:resize(1))
    app.bind('<Control-minus>',lambda e:resize(-1))
    reload_data()
    app.mainloop()

if __name__=='__main__':
    main()
