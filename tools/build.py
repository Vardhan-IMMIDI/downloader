"""Builds public/ (zips + homepage) from public/manual.pdf. Needs poppler (pdftotext, pdftoppm)."""
import html, os, unicodedata, re, subprocess, tempfile, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = f"{ROOT}/public/manual.pdf"
NAMES = {1: "Flutter and Dart Setup", 2: "Basic and Layout Widgets", 3: "Responsive UI", 4: "Navigation and Routes",
         5: "Stateful Widgets and State Management", 6: "Custom Widgets and Themes", 7: "Forms and Validation",
         8: "Animations", 9: "REST API", 10: "Testing and Debugging"}
CONCL = {1: "Flutter and Dart were installed and verified, and a basic Dart program was run.",
         2: "Text, Image, Container, Row, Column and Stack widgets were used to build screens.",
         3: "MediaQuery, LayoutBuilder and breakpoints make the UI adapt to the screen size.",
         4: "Navigator.push, Navigator.pop and named routes move between screens.",
         5: "setState handles local state and Provider shares state across screens.",
         6: "Custom widgets give reusable components and themes give a consistent style.",
         7: "Form fields collect input and validators reject invalid data.",
         8: "AnimatedContainer, AnimatedOpacity and AnimatedSlide animate widgets simply.",
         9: "The http package fetches JSON from a REST API and the UI shows it in a list.",
         10: "Widget tests check the UI automatically and the debugging tools help to fix issues."}
PUBSPEC5 = """name: flutter_application_1
description: A new Flutter project.
publish_to: 'none'
version: 1.0.0+1
environment:
  sdk: ^3.9.0
dependencies:
  flutter:
    sdk: flutter
  cupertino_icons: ^1.0.8
  provider: ^6.1.2
dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^5.0.0
flutter:
  uses-material-design: true
"""
MAIN10 = """import 'package:flutter/material.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        appBar: AppBar(title: Text('Widget Testing')),
        body: Center(
          child: ElevatedButton(onPressed: () {}, child: Text('Click Me')),
        ),
      ),
    );
  }
}
"""
SKIP = ("USER INTERFACE DESIGN USING FLUTTER", "M L REKHA", "ML REKHA")
FIXED = []

def reindent(code):
    level, out = 0, []
    for line in code.split("\n"):
        opens = closes = lead = 0
        i, quote, seen = 0, None, False
        while i < len(line):
            c = line[i]
            if quote:
                if c == "\\": i += 1
                elif c == quote: quote = None
            elif c in "'\"": quote = c
            elif line.startswith("//", i): break
            elif c in "([{": opens += 1; seen = True
            elif c in ")]}":
                closes += 1
                if not seen: lead += 1
                seen = True
            else:
                if not c.isspace(): seen = True
            i += 1
        out.append("  " * max(level - lead, 0) + line)
        level += opens - closes
    if level == 1:  # the manual left out the last closing brace
        out.append("}"); level = 0; FIXED.append(code[:40])
    assert level == 0, "unbalanced brackets: " + code[:60] + " ... " + code[-300:]
    return "\n".join(out) + "\n"

def run_steps(n, part, files):
    d = f"..\\exp{n}\\{part}"
    sep = lambda p: f"cp ../exp{n}/{part}/{p}"
    if n == 1 and part == "b":
        return "No Flutter project is needed for this program. Open a terminal and run:\n```\ncd exp1\\b\ndart run program1b.dart\n```\n"
    if n == 1:
        return "This part has no program. Follow the installation steps above, then check:\n```\nflutter doctor\ndart --version\n```\n"
    extra = {"5b": "flutter pub add provider", "9a": "flutter pub add http", "9b": "flutter pub add http"}.get(f"{n}{part}", "")
    test = ""
    if n == 10 and part == "a":
        test = (f"6. Copy the test file, then run the test:\n```\ncopy /Y {d}\\test\\widget_test.dart test\\widget_test.dart\n"
                f"flutter test\n```\nExpected: `All tests passed!`\n")
    step = 4
    lines = [f"1. Open a terminal in the folder that contains the unzipped `exp{n}` folder.",
             "2. Create a project (skip if you already made `flutter_application_1`):\n```\nflutter create flutter_application_1\ncd flutter_application_1\n```",
             f"3. Replace the project's `lib/main.dart` with this part's file:\n```\ncopy /Y {d}\\lib\\main.dart lib\\main.dart      (Windows)\n{sep('lib/main.dart')} lib/main.dart      (macOS / Linux)\n```"]
    if extra:
        lines.append(f"{step}. Add the package this program needs:\n```\n{extra}\n```"); step += 1
    lines.append(f"{step}. Start an emulator (Android Studio > Device Manager > play button) or connect a phone, then run:\n```\nflutter run\n```\n"
                 "   No emulator? Run in the browser with `flutter run -d chrome`.")
    tip = {3: "\nResize the window (Chrome or Windows desktop) to see the layout change at the breakpoints.",
           9: "\nNeeds an internet connection.", 2: "\nPart a loads an image from the internet.",
           8: "\nPress the button to see the animation."}.get(n, "")
    return "\n".join(lines) + "\n" + test + tip + "\n"

pages = int(re.search(r"Pages:\s+(\d+)", subprocess.check_output(["pdfinfo", PDF], text=True))[1])
page_text = [subprocess.check_output(["pdftotext", "-raw", "-f", str(p), "-l", str(p), PDF, "-"], text=True) for p in range(1, pages + 1)]
first_page = {}
for p, t in enumerate(page_text, 1):
    for m in re.finditer(r"Exp\w*riment-(\d+)", t):
        first_page.setdefault(int(m[1]), p)
raw = unicodedata.normalize("NFKC", "\n".join(page_text)).replace("\f", "\n")
raw = "\n".join(l for l in raw.split("\n") if l.strip() not in SKIP)
segs = re.split(r"Exp\w*riment-(\d+)", raw)
texts = {int(segs[i]): segs[i + 1] for i in range(1, len(segs), 2)}

cards = ""
for n in range(1, 11):
    lines = [l.strip() for l in texts[n].split("\n")]
    a_title, b_title = re.search(r"a\)\s*(.*)\n\s*b\)\s*(.*)", "\n".join(lines)).groups()
    aims = [i for i, l in enumerate(lines) if re.match(r"Aim\b", l)]
    assert len(aims) == 2, n
    bstart = max(i for i, l in enumerate(lines[:aims[1]]) if l.startswith("b) "))
    chunks = {"a": lines[aims[0]:bstart], "b": lines[aims[1]:]}
    titles = {"a": a_title, "b": b_title}
    last = first_page[n + 1] if n < 10 else pages
    images = {}
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-jpeg", "-jpegopt", "quality=88", "-r", "130", "-f", str(first_page[n]), "-l", str(last), PDF, f"{tmp}/page"], check=True)
        images = {f: open(f"{tmp}/{f}", "rb").read() for f in sorted(os.listdir(tmp))}
    files, md = {}, f"# Experiment {n}: {NAMES[n]}\n\n"
    for part in "ab":
        s = "\n".join(chunks[part])
        m = re.search(r"(?m)^Program:\s*$", s)
        head, rest = (s[:m.start()], s[m.end():]) if m else (s, "")
        code_s, _, out = rest.partition("\nOutput:")
        blocks, cur, buf = {}, "main", []
        for l in code_s.split("\n"):
            if re.fullmatch(r"Main\.dart|pubspec\.yaml|widget_test\.dart", l):
                blocks[cur] = buf; cur, buf = l, []
            elif l and l != "Program:": buf.append(l)
        blocks[cur] = buf
        dart = {k: reindent("\n".join(v)) for k, v in blocks.items() if v and k != "pubspec.yaml"}
        if n == 5 and part == "b":
            files["b/lib/main.dart"] = dart.get("Main.dart"); files["b/pubspec.yaml"] = PUBSPEC5
        elif n == 10 and part == "a":
            files["a/lib/main.dart"] = MAIN10; files["a/test/widget_test.dart"] = dart["widget_test.dart"]
        elif n == 1 and part == "b":
            files["b/program1b.dart"] = dart["main"]
        elif dart:
            files[f"{part}/lib/main.dart"] = dart["main"]
        procedure = "\n".join(l + "  " for l in head.split("\n") if l)
        code_md = "".join(f"\n## Program ({k})\n```dart\n{v}```\n" for k, v in [(f, c) for f, c in files.items() if f.startswith(part + "/") and f.endswith(".dart")])
        if n == 5 and part == "b": code_md += f"\n## pubspec.yaml\n```yaml\n{PUBSPEC5}```\n"
        out_text = "\n".join(l for l in out.split("\n") if l.strip())
        md += (f"---\n## {part}) {titles[part]}\n\n{procedure}\n{code_md}\n" +
               (f"## Output (from the manual)\n```\n{out_text}\n```\n" if out_text else "") +
               f"\n## How to run part {part})\n{run_steps(n, part, files)}\n")
    if n == 4: note = "\n## Change from the manual\nIn part b the manual's code is missing the closing `}` of the `ProfilePage` class; it has been added.\n"
    else: note = ""
    if n == 10: note = "\n## Change from the manual\nThe manual's `Main.dart` for part a is actually the test file, so `a/lib/main.dart` is a small app with the 'Widget Testing' title and 'Click Me' button that the test expects.\n"
    md += (f"---\n## Conclusion\n{CONCL[n]}\n{note}\n## Manual pages (aim, procedure, program and output screenshots)\n" +
           "\n".join(f"![Manual page](images/{f})" for f in images) + "\n")
    with zipfile.ZipFile(f"{ROOT}/public/files/exp{n}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"exp{n}/README.md", md)
        for f, c in files.items(): z.writestr(f"exp{n}/{f}", c)
        for f, data in images.items(): z.writestr(f"exp{n}/images/{f}", data)
    print(n, first_page[n], last, sorted(files))
    q = f"a) {html.escape(a_title)}<br>b) {html.escape(b_title)}"
    cards += f'<li><a href="/{n}"><span class="num">{n}</span><span><strong>{NAMES[n]}</strong><span class="q">{q}</span></span></a></li>\n'

page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Flutter UI Design Lab</title><style>
:root{color-scheme:light dark;--bg:#f4f6f8;--card:#fff;--text:#17202a;--muted:#4a5563;--accent:#1d4ed8;--line:#dde2e8}
@media(prefers-color-scheme:dark){:root{--bg:#11151a;--card:#1a2028;--text:#eef1f4;--muted:#b6bfca;--accent:#8ab0ff;--line:#2c3541}}
body{margin:0;background:var(--bg);color:var(--text);font:18px/1.6 system-ui,sans-serif}
main{max-width:46rem;margin:auto;padding:2rem 1rem}
ul{list-style:none;padding:0}
a{color:inherit;text-decoration:none}
li a,.pdf{display:flex;gap:1rem;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1rem;margin-bottom:.8rem}
li a:hover,.pdf:hover{border-color:var(--accent)}
.num{font-size:1.5rem;font-weight:700;color:var(--accent);min-width:2.2rem}
strong{display:block;font-size:1.15rem}
.q{display:block;color:var(--muted);font-size:1rem}
</style></head><body><main>
<h1>User Interface Design using Flutter</h1><p>Click an experiment to download it.</p>
<a class="pdf" href="/pdf"><strong>Download the full manual (PDF)</strong></a>
<ul>
""" + cards + "</ul></main></body></html>\n"
open(f"{ROOT}/public/index.html", "w", encoding="utf-8").write(page)
