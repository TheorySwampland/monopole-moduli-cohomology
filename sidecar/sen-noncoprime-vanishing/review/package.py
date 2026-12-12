"""Build the private review archive from an explicit list of allowed files."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from stat import S_IFREG
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "output" / "sen-vanishing.zip"
TIME = (2026, 12, 12, 0, 0, 0)
DOCS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
CHAPTERS = ("abstract", "intro", "cover", "framework", "phase", "cone", "induction",
            "consequence", "slice", "glue", "block", "model", "assembly", "degree",
            "boundary", "significance")
REJECT = re.compile(
    r"Reiko|Yurie|ACACIA0047|\bLacia\b|t13y|t147|t16h|paper-18|"
    r"research-(?:task|discussion|atlas-comparator)|codex|localhost|"
    r"/(?:Users|home|private|tmp)/|\b[A-Z]:\\Users\\|file:/{2,}|"
    r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", re.I)


def read_public(name):
    p = ROOT / name
    if p.resolve() != p or not p.is_file():
        raise ValueError(name)
    body = p.read_bytes()
    if name == "tex/style.tex":
        # Select the declared standard amsthm branch unconditionally.
        start = body.index(br"\newif\ifLocalTheorem")
        choose = body.index(br"\usepackage{amsthm}", start)
        end = body.index(b"\\fi\n\\ifChinese", choose)
        body = body[:start] + body[choose:end] + body[end + 4:]
    if name.endswith(".pdf"):
        if not body.startswith(b"%PDF-"):
            raise ValueError(name)
    else:
        found = REJECT.search(body.decode("utf-8"))
        if found:
            raise ValueError(f"Check {name} for {found[0]}")
    return body


def inventory():
    names = ["README.md", "NOTICE.md", "PRIOR.md", "RESULT.md",
             "build.sh", "check.py", "example.py", "output/pdf/SHA256SUMS"]
    names += [f"output/pdf/{name}.pdf" for name in DOCS]
    names += [f"tex/{name}.tex" for name in
              (*DOCS, "paper", "significance", "style", "notation", "reference")]
    names += [f"tex/{lang}/{chapter}.tex" for lang in ("en", "zh") for chapter in CHAPTERS]
    files = {name: read_public(name) for name in sorted(names)}
    for line in files["output/pdf/SHA256SUMS"].decode().splitlines():
        expected, doc = line.split()
        if sha256(files["output/pdf/" + doc]).hexdigest() != expected:
            raise ValueError("Digest mismatch for " + doc)
    for name in names:
        if name.endswith(".md"):
            for target in re.findall(r"\]\(([^)]*)\)", files[name].decode()):
                if not target.startswith("https://") and target not in files:
                    raise ValueError(f"Missing link {target} in {name}")
    files["SHA256SUMS"] = "".join(f"{sha256(data).hexdigest()}  {name}\n"
                                 for name, data in files.items()).encode()
    return files


def main():
    files = inventory()
    stream = BytesIO()
    with ZipFile(stream, "w") as z:
        for name, data in sorted(files.items()):
            entry = ZipInfo("monopole/" + name, TIME)
            entry.create_system = 3
            entry.external_attr = (S_IFREG | (0o755 if name == "build.sh" else 0o644)) << 16
            z.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(stream) as z:
        if z.testzip() is not None or sorted(z.namelist()) != sorted("monopole/" + n for n in files):
            raise ValueError("Archive integrity failure")
        for name, data in files.items():
            if z.read("monopole/" + name) != data:
                raise ValueError(name)
    binary = stream.getvalue()
    ZIP.write_bytes(binary)
    print(f"{len(files)} files, {len(binary)} bytes")
    print(f"{sha256(binary).hexdigest()}  {ZIP.name}")


if __name__ == "__main__":
    main()
