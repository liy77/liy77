"""Draws the pixel-art terminal SVGs of the profile. Standard library only."""
import json, os, pathlib, urllib.request

USER = "liy77"
ASSETS = pathlib.Path(__file__).resolve().parents[2] / "assets"

# 5x7 bitmap font: one string of 7 rows per glyph.
FONT = {
 "A":"01110 10001 10001 11111 10001 10001 10001","B":"11110 10001 10001 11110 10001 10001 11110",
 "C":"01110 10001 10000 10000 10000 10001 01110","D":"11110 10001 10001 10001 10001 10001 11110",
 "E":"11111 10000 10000 11110 10000 10000 11111","F":"11111 10000 10000 11110 10000 10000 10000",
 "G":"01110 10001 10000 10111 10001 10001 01111","H":"10001 10001 10001 11111 10001 10001 10001",
 "I":"01110 00100 00100 00100 00100 00100 01110","J":"00111 00010 00010 00010 00010 10010 01100",
 "K":"10001 10010 10100 11000 10100 10010 10001","L":"10000 10000 10000 10000 10000 10000 11111",
 "M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001",
 "O":"01110 10001 10001 10001 10001 10001 01110","P":"11110 10001 10001 11110 10000 10000 10000",
 "Q":"01110 10001 10001 10001 10101 10010 01101","R":"11110 10001 10001 11110 10100 10010 10001",
 "S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100",
 "U":"10001 10001 10001 10001 10001 10001 01110","V":"10001 10001 10001 10001 10001 01010 00100",
 "W":"10001 10001 10001 10101 10101 10101 01010","X":"10001 10001 01010 00100 01010 10001 10001",
 "Y":"10001 10001 01010 00100 00100 00100 00100","Z":"11111 00001 00010 00100 01000 10000 11111",
 "0":"01110 10001 10011 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110",
 "2":"01110 10001 00001 00010 00100 01000 11111","3":"11110 00001 00001 01110 00001 00001 11110",
 "4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 11110 00001 00001 10001 01110",
 "6":"00110 01000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000",
 "8":"01110 10001 10001 01110 10001 10001 01110","9":"01110 10001 10001 01111 00001 00010 01100",
 ".":"00000 00000 00000 00000 00000 01100 01100",",":"00000 00000 00000 00000 01100 00100 01000",
 ":":"00000 01100 01100 00000 01100 01100 00000","/":"00001 00010 00010 00100 01000 01000 10000",
 "-":"00000 00000 00000 11111 00000 00000 00000","+":"00000 00100 00100 11111 00100 00100 00000",
 "_":"00000 00000 00000 00000 00000 00000 11111","$":"00100 01111 10100 01110 00101 11110 00100",
 "~":"00000 00000 01000 10101 00010 00000 00000",">":"10000 01000 00100 00010 00100 01000 10000",
 "*":"00000 00100 10101 01110 10101 00100 00000","!":"00100 00100 00100 00100 00100 00000 00100",
 "?":"01110 10001 00001 00010 00100 00000 00100","'":"00100 00100 01000 00000 00000 00000 00000",
 "(":"00010 00100 01000 01000 01000 00100 00010",")":"01000 00100 00010 00010 00010 00100 01000",
 "#":"01010 01010 11111 01010 11111 01010 01010","@":"01110 10001 10111 10101 10111 10000 01110",
 "|":"00100 00100 00100 00100 00100 00100 00100","=":"00000 00000 11111 00000 11111 00000 00000",
 "&":"01100 10010 10100 01000 10101 10010 01101","%":"11000 11001 00010 00100 01000 10011 00011",
}

BG, BAR, LINE = "#0b0e14", "#161b26", "#2b3346"
FG, DIM, RED = "#e6edf3", "#8b96ad", "#ff4d5a"
GREEN, YELLOW, CYAN, PINK = "#5af78e", "#ffd866", "#57d7ff", "#ff7ac6"

def path(x, y, rows, s, on="1"):
    d = ""
    for j, row in enumerate(rows):
        for i, c in enumerate(row):
            if c == on:
                d += f"M{x+i*s} {y+j*s}h{s}v{s}h-{s}z"
    return d

def text(x, y, string, color=FG, s=2):
    d = ""
    for n, ch in enumerate(string.upper()):
        if ch != " ":
            d += path(x + n * 6 * s, y, FONT[ch].split(), s)
    return f'<path fill="{color}" d="{d}"/>'

def width(string, s=2):
    return (len(string) * 6 - 1) * s

def sprite(x, y, rows, palette, s):
    return "".join(f'<path fill="{c}" d="{path(x, y, rows, s, k)}"/>' for k, c in palette.items())

def window(name, w, h, title, body, label):
    dots = "".join(f'<rect x="{14+i*18}" y="11" width="10" height="10" fill="{c}"/>'
                   for i, c in enumerate((RED, YELLOW, GREEN)))
    frame = f"M4 0H{w-4}v4h4V{h-4}h-4v4H4v-4H0V4h4z"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" role="img" aria-label="{label}">
<title>{label}</title>
<style>
.l{{animation:show .01s steps(1) both}}
.c{{animation:blink 1s steps(1) infinite}}
.b{{animation:bob 1.6s steps(2) infinite}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes bob{{50%{{transform:translateY(4px)}}}}
@media (prefers-reduced-motion:reduce){{.l,.c,.b{{animation:none}}}}
</style>
<path fill="{LINE}" d="{frame}"/>
<rect x="3" y="3" width="{w-6}" height="{h-6}" fill="{BG}"/>
<rect x="3" y="3" width="{w-6}" height="27" fill="{BAR}"/>
{dots}{text((w-width(title))//2, 9, title, DIM)}
{body}
</svg>'''
    (ASSETS / name).write_text(svg, encoding="utf-8")

def line(delay, content):
    return f'<g class="l" style="animation-delay:{delay}s">{content}</g>'

def cursor(x, y):
    return f'<rect class="c" x="{x}" y="{y}" width="10" height="14" fill="{GREEN}"/>'

def prompt(y, command):
    head = "liy@moon:~$ "
    return text(24, y, head, GREEN) + text(24 + len(head) * 12, y, command)

CAT = ["..k..........k..", ".krk........krk.", ".krrk......krrk.", ".kwwkkkkkkkkwwk.",
       "kwwwwwwwwwwwwwwk", "kwwkkwwwwwwkkwwk", "kwwkcwwwwwwkcwwk", "kwwwwwwppwwwwwwk",
       "kpwwwwkwwkwwwwpk", "kwwwwwwkkwwwwwwk", ".kwwwwwwwwwwwwk.", "..krrrrrrrrrrk..",
       "..kwwwwyywwwwk..", "..kwwwwwwwwwwk..", "..kwwk.kk.kwwk..", "..kkkk....kkkk.."]
CAT_COLORS = {"k": "#3a4460", "w": FG, "r": RED, "p": PINK, "c": CYAN, "y": YELLOW}

def hero():
    b = line(0.1, prompt(48, "whoami"))
    b += line(0.5, text(24, 82, "LIY", RED, 10) + text(27, 85, "LIY", "#7a1f2b", 10) + text(24, 82, "LIY", FG, 10))
    b += line(0.9, text(24, 172, "SYSTEMS & LANGUAGE DEVELOPER", YELLOW, 3))
    b += line(1.3, text(24, 210, "I BUILD COMPILERS, UI TOOLKITS AND DEV TOOLS.", FG))
    b += line(1.7, text(24, 234, "SAO PAULO, BRAZIL  |  MOONSOFTWORKS", DIM))
    b += line(2.1, prompt(272, "./hire_me.sh"))
    b += line(2.6, text(24, 298, "> STATUS: OPEN TO OPPORTUNITIES", GREEN))
    b += line(3.0, prompt(332, "") + cursor(168, 332))
    b += f'<g class="b">{sprite(660, 72, CAT, CAT_COLORS, 10)}</g>'
    window("hero.svg", 860, 364, "liy@moon: ~", b,
           "Liy, systems and language developer from Sao Paulo, Brazil. Open to opportunities.")

STACK = [
    ("LANGUAGES", RED, ["C", "C++", "RUST", "TYPESCRIPT", "JAVASCRIPT", "GO", "JAVA", "PYTHON"]),
    ("SYSTEMS", YELLOW, ["COMPILERS", "LLVM", "X86-64", "VM / JIT", "LINUX", "WINDOWS"]),
    ("WEB / UI", CYAN, ["NODE.JS", "WEBASSEMBLY", "WEBGPU", "NATIVE UI"]),
    ("DATA / OPS", PINK, ["SQLITE", "POSTGRESQL", "GIT", "GITHUB ACTIONS"]),
]

def stack():
    b = line(0.1, prompt(48, "ls ~/skills"))
    y, delay = 82, 0.4
    for name, color, items in STACK:
        b += line(delay, text(24, y + 7, name, color))
        x = 176
        for item in items:
            w = width(item) + 20
            if x + w > 836:
                x, y = 176, y + 38
            b += line(delay, f'<rect x="{x+3}" y="{y+3}" width="{w}" height="28" fill="{color}" opacity=".35"/>'
                      f'<rect x="{x}" y="{y}" width="{w}" height="28" fill="{BAR}" stroke="{color}" stroke-width="2"/>'
                      + text(x + 10, y + 7, item))
            x += w + 12
            delay = round(delay + 0.08, 2)
        y += 46
    window("stack.svg", 860, y + 8, "skills", b,
           "Skills: " + ", ".join(i for _, _, items in STACK for i in items))

PROJECTS = [
    ("mikasa", "RUST", RED, ["A PROGRAMMING LANGUAGE WITH", "ITS OWN NATIVE COMPILER,", "VM AND OPTIONAL JIT."]),
    ("openbuild", "MIKASA / TYPESCRIPT", GREEN, ["A TERMINAL IDE WITH A", "BUILT-IN CODING AGENT.", "ONE NATIVE .EXE."]),
    ("mocida", "C", CYAN, ["NATIVE UI TOOLKIT IN C:", "LIQUID SURFACES, 3D SCENES,", "WEBASSEMBLY AND WEBGPU."]),
    ("darkcord", "TYPESCRIPT", PINK, ["A NODE.JS LIBRARY FOR THE", "DISCORD API, PUBLISHED", "ON NPM."]),
    ("httpcord", "GO", CYAN, ["DISCORD HTTP INTERACTIONS,", "SIMPLE AND DIRECT,", "WRITTEN IN GO."]),
    ("lson", "RUST", YELLOW, ["TYPED CONFIG FILES:", "SCHEMAS, VALIDATION,", "MIGRATION AND ENCRYPTION."]),
]

def cards(stars):
    for repo, lang, color, desc in PROJECTS:
        b = text(20, 46, repo, color, 4)
        b += "".join(text(20, 90 + i * 22, d) for i, d in enumerate(desc))
        b += f'<rect x="20" y="166" width="10" height="10" fill="{color}"/>' + text(38, 164, lang, DIM)
        if stars.get(repo, 0) > 1:
            n = str(stars[repo])
            x = 400 - width(n)
            b += text(x, 164, n, YELLOW) + text(x - 16, 164, "*", YELLOW)
        window(f"card-{repo}.svg", 420, 196, "~/" + repo, b, f"{repo}: {' '.join(desc).lower()}")

def stats(numbers):
    b = line(0.1, prompt(48, "git log --stat"))
    for i, (value, label, color) in enumerate(numbers):
        x = 24 + i * 206
        s = str(value)
        b += line(0.4 + i * 0.2, f'<rect x="{x}" y="80" width="194" height="92" fill="{BAR}"/>'
                  f'<rect x="{x}" y="80" width="194" height="4" fill="{color}"/>'
                  + text(x + (194 - width(s, 5)) // 2, 100, s, color, 5)
                  + text(x + (194 - width(label)) // 2, 148, label, DIM))
    window("stats.svg", 860, 192, "stats", b, ", ".join(f"{v} {l.lower()}" for v, l, _ in numbers))

def api(url, data=None):
    req = urllib.request.Request("https://api.github.com/" + url, data=data, headers={
        "User-Agent": "liy77-profile", "Authorization": f"Bearer {os.environ['GH_TOKEN']}"})
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)

def main():
    ASSETS.mkdir(exist_ok=True)
    repos = []
    page = 1
    while batch := api(f"users/{USER}/repos?per_page=100&page={page}"):
        repos += batch
        page += 1
    own = [r for r in repos if not r["fork"]]
    query = f'{{user(login:"{USER}"){{followers{{totalCount}} contributionsCollection{{contributionCalendar{{totalContributions}}}}}}}}'
    user = api("graphql", json.dumps({"query": query}).encode())["data"]["user"]
    hero()
    stack()
    cards({r["name"]: r["stargazers_count"] for r in own})
    stats([
        (user["contributionsCollection"]["contributionCalendar"]["totalContributions"], "COMMITS & MORE/YR", GREEN),
        (sum(r["stargazers_count"] for r in own), "STARS", YELLOW),
        (len(own), "OWN REPOS", CYAN),
        (user["followers"]["totalCount"], "FOLLOWERS", PINK),
    ])

if __name__ == "__main__":
    main()
