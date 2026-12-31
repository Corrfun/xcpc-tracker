"""题单解析、进度存储和题目导航。"""
from pathlib import Path
import os
import json
import shutil
import hashlib
import re
import tempfile
import webbrowser

BASE = Path(__file__).resolve().parent
ROOT = BASE / 'data'
MODULES = {'数据结构':'数据结构题单', '字符串':'字符串题单', '数学':'数学题单', 'DP':'动态规划题单', '图论':'图论题单',
           '计算几何':'计算几何题单', '博弈论':'博弈论题单', '贪心':'贪心题单', '枚举优化':'枚举优化题单', 'Ad Hoc':'AdHoc题单'}
ROW = re.compile(r'^\| ([☐☑]) \| \[(.*?)\]\(([^)]+)\) \| (.*?) \|\r?$',re.M)

def sections(lines):
    path = []
    for line in lines:
        h = re.match(r'^(#{2,4}) (.+)', line.rstrip('\r\n'))
        if h:
            path = path[:len(h[1])-2] + [h[2]]
        yield ' › '.join(path), bool(h)


def load(folder=ROOT, readings=None, directory=None):
    result = []
    for name, stem in MODULES.items():
        lines = (folder/(stem+'.md')).read_text('utf8').splitlines()
        for line, (section, heading) in zip(lines, sections(lines)):
            if heading and directory is not None:
                directory.setdefault(name, []).append(section)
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
TREE_EDITION = {
    "AdHoc题单.md": "7236791819fdb995bdca53f12aa53e08f3bf947e5339d647f6936614a9188662",
    "动态规划题单.md": "c46b8cfec3a82e1089f5f003b769cdf426e7706d8359ff6f128a0310031234db",
    "图论题单.md": "d9b4b5e6166d09f98302ebf348c626bc0e5a91278ea51c6e4d600ed68eb477dd",
    "字符串题单.md": "e9e38eab15bb388a563324b7cbdbbbdc80a0298b30647d1217242c68476f6f23",
    "数学题单.md": "a7ed7f7e84b248d55c1acf5bda326c5d791ed8e0c60338c15c258f0cf55f7feb",
    "数据结构题单.md": "31ffd154920ef6c9a6068e6a98a6b24539d4e2a535d8ce29af6fdd0eff0fbb99",
    "枚举优化题单.md": "9fcfc802f56c12ff2d24047fa95d4b730c4ab7dcd961b5cb8bb12098606faed8",
    "计算几何题单.md": "81d76a718abf3b27accfa23a6fb87aeac4bc367f1c6f46bef13cb47986211d0c",
    "贪心题单.md": "831ad1aebc91618835d21c34980216e4a04006b22c975f5599e4d16787fe668c"
}
TREE_DP_EDITION = {
    "AdHoc题单.md": "8f84d55f8d6fa45e051981527607c8f4ade8077b113e1def1de1dc53220ca982",
    "动态规划题单.md": "c43c1750e2d9c31f74477d8fa0c4900703c4da460efc7b049037f8d30e5666e6",
    "图论题单.md": "8ec2a3c6a1fa5a2e96fd638219576c2731030537395a0dd1bc4bf20dab210228",
    "字符串题单.md": "7b9d8f3fcdf82c52dac29d1491f04e999e1373dc1761ab91b431a83afe989a2f",
    "数学题单.md": "53408bdaaf888c4e93071719e9f8ec530ecd8254569b700e7919244be63f7c54",
    "数据结构题单.md": "3d1e635f0bc303bc5f5eceed73715918fd0b2e087a079e8e88f8033c76bfe6f8"
}
NUMBERED_EDITION = {
    "数据结构题单.md": "ed938d22deae060d9c7de67e025879156d0536eb4b1d3787720eef7fdaa8929a",
    "字符串题单.md": "59157432f35d5652834259bdad0890788378e99c7e70d8ae16d9c6df3582ec4e",
    "图论题单.md": "3b514f7ce4eecf95aab00db984d2ef29755b256e38fc76fbde4146338a407560",
    "动态规划题单.md": "01d7462222e6c28ec5d3fa2fa2c34469062e97a927e1eb8e0c65d117081dce23",
    "数学题单.md": "15af6f7530f65ed7c676fb6787548aef8d2bed957cc8cecdd2f3b95b77fa7eec",
    "计算几何题单.md": "d5f775f79605d8f2fface579701df664eeddc2707c0f54ebf9732f43b66e3e19",
    "贪心题单.md": "6d28156cbe07ee9d31e4982ec8746a9cc27da5390ba07ce6cc34c43b4b7bd556",
    "枚举优化题单.md": "d8074b7c84e35e6b1853de124aa1ec9ffe2517581bf3a1336dd155e02845e263",
    "AdHoc题单.md": "1d393fc0712fd4e0f586552ba4ca2aa8a0aafdd5a27f9aacab56410a2bed4411"
}
RATED_EDITION = {
    "数学题单.md": "e23574f890200f263488744f499bd1b4742568ab6b47a8d5ffa884473006b505",
    "数据结构题单.md": "8c9281da8a6ca2a0f4affc14ad0bad3eaccc4755b075d8a3025b8d5c1214a2c6",
    "字符串题单.md": "35fd307fc4c8b51d2bf79f04ec516a067a2e463a0e05cdca571eb715af266397"
}
NEXT_EDITION = {
    "博弈论题单.md": "38c9f14fc7b4c23fb4a00dd2936591d0f4ff2e89bddfb9d2bdf712f558dca041",
    "字符串题单.md": "73e4adec82f8669245c56c69f9df0eb5c29832489de7448ca281bbab685f5d17",
    "数据结构题单.md": "0e26d4148ae37ab4b413d46989eec4b650fd11c3fda950fc92781e643e980810",
    "图论题单.md": "3960054d453eef5c5709f0afeb325c3c43bf34a3f6e874607e061fe576f420a0",
    "AdHoc题单.md": "e8cc97d0031b30d89310e7fbe6fc23f20bb788f49166d69243cb5a2025494139",
    "数学题单.md": "3b18a4241c460d2043ec26fddb022ab9e9ad752801dbb82b13177dbf23046ae9",
    "动态规划题单.md": "a083fdd45bc73e5e69acf20e66620abd296bc30316a114c2831f1c5c3a17ebc7",
    "计算几何题单.md": "a924106212cd3c197b611e0503a7bcbc19da78e5f136b262f6e63302b174b819"
}
CF_AT_EDITION = {
    "图论题单.md": "763ad8610510efee7a113e454ca3b8947bad729e57b656aa1aeea733604ca61b",
    "动态规划题单.md": "01d82269b791eac5972e9d54d0d1e22382c5ef61c459eb3e14647385aee7c680",
    "数学题单.md": "60d595c9de629b85fe7cc168de55749e547e7e1e99ae29749e0ee62ed911ae1f",
    "数据结构题单.md": "e67ed35518ddd940dfb8565a2269c1d484f3bb5c5e5b8de2ea8433af02e46f21",
    "贪心题单.md": "193ac026b7dd5824bfa2cedf5658e4f169e276116c8b091f12325f8343c355ea"
}
CF_2070_EDITION = {
    "枚举优化题单.md": "1381ffb469d66901108969e6a1e1d56edd0bc6191122dbaeda7cedba525126c5",
    "贪心题单.md": "f32ba3dcaf638d0685308ffb9b9701e8d7f38f65222ff52ecace8f4098df3904",
    "数学题单.md": "0ce2b9e97f108979322a1453021b286a73eb2c75b7f35e2b21f5da6cbc199b6e",
    "AdHoc题单.md": "31473ebbcd8d30d6253166adbe6da5df4ed037b32430b5dce471e2f1232976d8",
    "动态规划题单.md": "3bd5f7dfaa2417c008f694071a9de6fe79409bd1864b86394904c0ad64d9507e",
    "博弈论题单.md": "db4fe5b202870aef3911a105108b9a59ff90d97bf50dca599e999175aaf7aa3a"
}
ABC_360_EDITION = {
    "动态规划题单.md": "c61b574f07a567ea4dcd6678d29767a6aa6b17b6453885c02b97106adaf50688",
    "数据结构题单.md": "852610d4a91a2d070ef26922870c37ca6998ada472807e5e1b71f72bfe1f9e49",
    "字符串题单.md": "beb53a3e122baa5a3f5032dcb368b2e92558aceef3a8bc211ed5b5c4377615d2",
    "数学题单.md": "3502e362805309af972a9b474c5c95ba0d04919ddf452f16b055733332cca87a",
    "枚举优化题单.md": "ad6e8c5e409b8da633a9671023544297ab3d49bd11c1b808f2003f1f314ac565",
    "贪心题单.md": "57d909503e33b6ac817b4d1a6f52f125e81f7434a488748678049159571a1d0e",
    "图论题单.md": "e2cdc0490f993593328543b5370de2f82ccc75755cbad50a27a64a3408e698ee"
}
CF_GAMES_EDITION = {
    "计算几何题单.md": "f01fd7e90b685465005bbf58c1c0d7911e0ece7ba661b8ad6ad8df62b2368c4f",
    "博弈论题单.md": "fd6904ff29c489ece41459144aa621b559cb021b4d273e5deee2ea2bbc2ce24d",
    "图论题单.md": "8e4353c20e97742a64e16b8119a23158c95e9fdd5b5dea021ffdaad373f62628",
    "字符串题单.md": "7ebe44e1fb1fe18f3972cb0e0e45ebd054911844936749c2f730f3575d2762be",
    "AdHoc题单.md": "2344a0d819cd1604c3c868f48b469536d8269d6a1852b4ceda82d808013e4fc7",
    "动态规划题单.md": "843e1c80535e236107500004fdbc6a22da408bf1a3baa9b1d028900692613afe",
    "数据结构题单.md": "a24be2324f2eeeb13cc92042974e0c711f34d0c7b575a3cd9c9cb3cddaa657f3"
}
ABC_310_EDITION = {
    "图论题单.md": "1f13aae7149f45ec26f95269e6642f158b69a408ee7d0688bb09224c4061c5fe",
    "数学题单.md": "dc46b84f0916a007274a1c43352a59b9f92d84d0770df30018e311ddd6be1cdc",
    "动态规划题单.md": "e3c53f693a0b618dc5ffc8bd44a5d2ce4902da3837e13a96301fa47c66f949a9",
    "枚举优化题单.md": "c2511f774bab02e17d17fa68b63e76911e8cd116d3826152f971c86679167e1e",
    "数据结构题单.md": "4d0864bfab5178cfec0bb0ebeaa66994dd41402aa33b488593b575ec251c3273",
    "计算几何题单.md": "2c014b49b1a8c3d888036e0e1eaf218a3edc4b6a401c461066398587a63ca91a"
}
AGC_055_EDITION = {
    "AdHoc题单.md": "79b87413822bde47284e1e4cb96dc034fcd8521f0786b1cb3239038667f08b80",
    "字符串题单.md": "5ee9288be145c12ee40ecaad8f46f8ea7d4688f9450a89aaf9989bfd86ee553d",
    "动态规划题单.md": "ccb6bc47547b90d000ae966a29e0a888f28b983e849917f1a68f760c33e91ad9",
    "图论题单.md": "c6bb1e5e7cc3d30500d6675df51793f373fc21f970a6fb1e4f2bfbe87946e292",
    "贪心题单.md": "865bb729ca94e4abdeb5646e9d91ae959a95dcd272bd9519452cc88d081984b6",
    "枚举优化题单.md": "f1de03cc92b2c71f0cd71a733386271071b35b873bd0c32e31e97088fce37297"
}
AGC_069_EDITION = {
    "图论题单.md": "d0f4cd6872124a9f4f3edaefa0adc1b423399d3d40321258705b09b61f0fcc5e",
    "动态规划题单.md": "3940b5c378be0d69fb05dbe621679152f0c83e55a55be1c14e0eab9410b5120f",
    "数学题单.md": "fd1eed34804d17a4c7b1c8d82e40d5d165daae9df08b1849b701e5f9a0743720",
    "计算几何题单.md": "2831f98fd503662887068de20acde61bbec9c60fe9fa5bb4fdf9d5c12b592df9",
    "AdHoc题单.md": "17b9510953b5bbd2636a5437b70216d8ebbdcfea1664d6f3e73683d950e1e0de"
}
AGC_047_EDITION = {
    "字符串题单.md": "e281fc6a47d6efd8665b475e7fe708c911831de40db41ba8d11b8bba76ed8df3",
    "数学题单.md": "94442281cb83d8de98772133b1d4eec9e39bc5b79d200bde1f45ac11aa0dc892",
    "贪心题单.md": "e08c0fd2b57ef6157cd76f1d23f8abe4b90f0f052a4ffa6c2964150d5b9b4af6",
    "动态规划题单.md": "b4ebe1a8cacdf2b9c59e629267cfbb542f86f7156036b46c88c8e6af07594c22",
    "AdHoc题单.md": "f4184b0789791b35d48c0d16c40d8e21c77f6bf1faffb2c89410dfd1e53216c7",
    "计算几何题单.md": "26e1a38924deaf4d10668fb7d9e2b2ab932ee38975b72114f9d77e6f2a7e2ae6"
}
AGC_040_EDITION = {
    "贪心题单.md": "12f414802f211bccb6be337d5ea0c0c9a64919ca9cdfdc7eaf3f9da79b5ab61c",
    "数学题单.md": "94a428e20c5c8a8d6699cdd1f698d07a6dba81ac31fcfc2e98f007bdcb743843",
    "AdHoc题单.md": "16b4b8b776584ba95ddb9f66ffadc554f400ece5b10697f961803d92fcd66945",
    "博弈论题单.md": "794d3b4bf63a5c5c5bcd81955ed4ef5b7282525917143f2cb2eee03e71e75cc5",
    "图论题单.md": "177d1baa229d69f26ee39ad9715b8a9d24dcea69e750713f4abfd86cbea23c83",
    "枚举优化题单.md": "74e1f60319e53a3787beaa83b0d75639c94575e81862d4f5ec53d6e0d968c272",
    "动态规划题单.md": "9cba30e41775d388e2cfccb18a2b1b264f2f4790345dca5c174e992ab254e2e7"
}
AGC_025_EDITION = {
    "数学题单.md": "dfa5b3999a8dd3fafa88781dbfbc0d031b63ab1f91edef6221f310b24adee05b",
    "枚举优化题单.md": "30c73ffecf8821d98d1712a266eeda6cf74d3e8b33b2209bd92ccdae24075452",
    "计算几何题单.md": "e65bfdc287a77c6b1bdd1eed6d2a526c465fc45bff7920a659d11e5009b27ba3",
    "贪心题单.md": "a1dd66a85971277e396314c3772786ea78a2c6965cc83dd9613ca7d268b5663c",
    "图论题单.md": "330fe00dbac04fecb639dbfa41cb77ae28b099c7c694aeaaeb461e30368e5b81",
    "动态规划题单.md": "82874d28934d748b1745dfce8b936da8d156600c4809740fcd88e472374830e3",
    "AdHoc题单.md": "a9fe01de848ac040faefa0a6745b359b33a390aa3d70464f15593e669d49e795",
    "博弈论题单.md": "be39f2bbbab7eaa223108387c90d4e6e7627c210b7f1f49d3f4763c1b5d21271"
}
REPLACEMENTS = {
    "https://judge.yosupo.jp/problem/static_range_count_distinct": "https://www.luogu.com.cn/problem/P1972",
    "https://judge.yosupo.jp/problem/range_kth_smallest": "https://www.luogu.com.cn/problem/P3834",
    "https://judge.yosupo.jp/problem/persistent_unionfind": "https://www.luogu.com.cn/problem/P3402"
}
EDITIONS = (PREVIOUS_EDITION, SPLIT_EDITION, TOPIC_EDITION, GRAPH_MATH_EDITION, NUMBER_THEORY_EDITION, ENUM_EDITION, MAP_EDITION, HIERARCHY_EDITION, RECENT_EDITION, ARC_EDITION, READING_EDITION, TREE_EDITION, TREE_DP_EDITION, NUMBERED_EDITION, RATED_EDITION, NEXT_EDITION, CF_AT_EDITION, CF_2070_EDITION, ABC_360_EDITION, CF_GAMES_EDITION, ABC_310_EDITION, AGC_055_EDITION, AGC_069_EDITION, AGC_047_EDITION, AGC_040_EDITION, AGC_025_EDITION)

def upgrade_lists():
    # 跨专题移动题目时，在替换任何文件前收集全部打卡。
    done = {m[3] for stem in MODULES.values() if (ROOT / (stem + '.md')).exists()
            for m in ROW.finditer((ROOT / (stem + '.md')).read_text('utf8')) if m[1] == '☑'}
    done.update(new for old,new in REPLACEMENTS.items() if old in done)
    pending = {}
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
        pending[path] = (original, text, fresh)

    # 若迁入题单被手改且缺少迁移题，保留原题单，避免丢题和进度。
    if not pending:
        return
    bundled = {m[3] for p in (BASE / 'examples').glob('*题单.md')
               for m in ROW.finditer(p.read_text('utf8'))}
    while pending:
        available = {m[3] for p in (ROOT / (stem + '.md') for stem in MODULES.values()) if p.exists()
                     for m in ROW.finditer(pending[p][2] if p in pending else p.read_text('utf8'))}
        missing = bundled - available
        blocked = [p for p, (_, text, _) in pending.items()
                   if any(REPLACEMENTS.get(m[3], m[3]) in missing for m in ROW.finditer(text))]
        if not blocked:
            break
        for path in blocked:
            del pending[path]

    for path, (original, _, fresh) in pending.items():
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
                re.fullmatch(r'https://(?:img\.atcoder\.jp/agc[0-9]{3}/editorial\.pdf#page=[1-9][0-9]*|atcoder\.jp/contests/[a-z0-9_]+/editorial(?:/\d+)?|www\.luogu\.com\.cn/problem/solution/P\d+|codeforces\.com/blog/entry/\d+)',v)}
    except (OSError,ValueError,AttributeError):
        return {}
