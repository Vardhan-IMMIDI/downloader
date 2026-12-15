"""Builds public/ (zips, manual PDF, homepage) from manual.md. Needs pandoc and wkhtmltopdf."""
import html, os, re, subprocess, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# number: (name, code file names, conclusion)
EXPS = {
 1: ("Network Devices and LAN Setup", [], "Studied the network devices and how to connect computers in a LAN."),
 2: ("Character and Bit Stuffing", ["character_stuffing", "bit_stuffing"], "Stuffing keeps frame delimiters from being confused with data."),
 3: ("Checksum", ["checksum"], "A checksum lets the receiver detect errors in received data."),
 4: ("Hamming Code", ["hamming_code"], "Hamming code detects and corrects a single-bit error."),
 5: ("Cyclic Redundancy Check (CRC)", ["crc"], "CRC detects transmission errors using polynomial division."),
 6: ("Go-Back-N Sliding Window", ["go_back_n"], "Go-Back-N resends from the lost frame onwards."),
 7: ("Selective Repeat", ["selective_repeat"], "Selective Repeat resends only the lost frames."),
 8: ("Stop and Wait", ["stop_and_wait"], "The sender waits for an acknowledgement before the next frame."),
 9: ("Leaky Bucket Congestion Control", ["leaky_bucket"], "The leaky bucket smooths bursty traffic to a steady rate."),
 10: ("Dijkstra's Shortest Path", ["dijkstra"], "Dijkstra's algorithm finds the shortest paths from one source."),
 11: ("Distance Vector Routing", ["distance_vector"], "Each node builds its routing table from its neighbours' distances."),
 12: ("Broadcast Tree", ["broadcast_tree"], "A broadcast tree reaches every host without loops."),
 13: ("Wireshark Packet Capture", [], "Wireshark captures, filters and inspects network packets."),
 14: ("Simple Nmap Scan", [], "Nmap finds open ports and services on a host."),
 15: ("OS Detection with Nmap", [], "Nmap can estimate the operating system and service versions."),
 16: ("NS2 Simulator", [], "NS2 simulates networks using Tcl scripts."),
}

with open(f"{ROOT}/manual.md", encoding="utf-8") as f:
    manual = f.read()
cards = ""
for section in re.split(r"(?m)^(?=## \d)", manual)[1:]:
    n = int(re.match(r"## (\d+)", section)[1])
    name, code_names, conclusion = EXPS[n]
    lines = section.split("\n")
    question = re.sub(r"^## \d+[).]\s*", "", lines[0])
    if n == 1:  # this heading is followed by the two aims
        question = question
    elif len(lines) > 1 and lines[1].startswith("### i)"):
        question += " " + lines[1].lstrip("# ")
    question = re.sub(r"^AIM:\s*", "", question)

    files, run = {}, []
    for code, base in zip(re.findall(r"(?ms)^```c\n(.*?)^```", section), code_names):
        files[f"{base}.c"] = code
        run.append(f"gcc {base}.c -o {base} -lm\n./{base}        # Windows: {base}.exe")
    if n in (14, 15):
        files["commands.sh"] = "".join(re.findall(r"(?ms)^```(?:bash|text)\n((?:\$ |sudo |nmap ).*?)^```", section)) if n == 14 else "".join(re.findall(r"(?ms)^```bash\n(.*?)^```", section))
        if n == 14: files["commands.sh"] = "nmap -T4 -F 127.0.0.1\n"
        run.append("Install Nmap from https://nmap.org, then run the commands one by one.\nScan only machines you have permission to scan.")
    if n == 16:
        files["simulation.tcl"] = re.findall(r"(?ms)^```tcl\n(.*?)^```", section)[-1]
        run.append("ns simulation.tcl")
    tool = "gcc" if code_names else {13: "wireshark", 14: "nmap", 15: "nmap", 16: "ns2 and nam"}.get(n, "nothing to install")
    files["requirements.txt"] = f"# System tools, not pip packages\n{tool}\n"
    howto = "## How to run\n```\n" + "\n\n".join(run) + "\n```\n\n" if run else ""
    files["README.md"] = f"# Experiment {n}: {name}\n\n{section.rstrip()}\n\n## Conclusion\n{conclusion}\n\n{howto}"
    with zipfile.ZipFile(f"{ROOT}/public/files/exp{n}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for filename, text in files.items():
            z.writestr(f"exp{n}/{filename}", text)
    cards += (f'<li><a href="/{n}"><span class="num">{n}</span><span><strong>{html.escape(name)}</strong>'
              f'<span class="q">{html.escape(question.replace("**", ""))}</span></span></a></li>\n')
    print(n, sorted(files))

page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CN Lab Manual</title><style>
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
<h1>CN Lab Manual</h1><p>Click an experiment to download it.</p>
<a class="pdf" href="/pdf"><strong>Download the full manual (PDF)</strong></a>
<ul>
""" + cards + "</ul></main></body></html>\n"
with open(f"{ROOT}/public/index.html", "w", encoding="utf-8") as f:
    f.write(page)

body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html", "-s", "--metadata", "pagetitle=CN Lab Manual", f"{ROOT}/manual.md"],
                      capture_output=True, text=True, check=True).stdout
style = "<style>body{font-family:sans-serif;max-width:none}pre{white-space:pre-wrap;background:#f4f4f4;padding:8px}table{border-collapse:collapse}td,th{border:1px solid #888;padding:4px}</style></head>"
subprocess.run(["wkhtmltopdf", "-q", "--encoding", "utf-8", "-", f"{ROOT}/public/manual.pdf"],
               input=body.replace("</head>", style), text=True, check=True)
