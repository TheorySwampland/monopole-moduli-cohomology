"""Check the parallel sources, delivered PDF digests and, optionally, a fresh build."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
DOCS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
DISPLAY = re.compile(r"(?:\\begin\{equation\}|\\\[)(.*?)(?:\\end\{equation\}|\\\])", re.S)
MARKS = re.compile(r"\\(label|eqref|ref|cite|href)(?:\[[^\]]*\])?\{([^}]+)\}")
ENV = re.compile(r"\\(begin|end)\{([^}]+)\}")
INLINE = re.compile(r"(?<!\\)\$([^$]+?)(?<!\\)\$")
LABELS = re.compile(r"^\\newlabel\{([^}]+)\}\{\{([0-9.]+)\}", re.M)
BUILD_ISSUE = re.compile(
    r"Missing character|Overfull \\[hv]box|Underfull \\[hv]box|^! |"
    r"^(?:LaTeX|Package [^ ]+|Class [^ ]+) (?:Font )?(?:Warning|Error)|"
    r"Undefined control sequence|There were undefined references", re.M)
EXPECTED = {"intro:main": "1.1", "framework:hyp": "3.1", "phase:lift": "4.1",
            "cone:local": "5.1", "induction:theorem": "6.1", "consequence:vanish": "7.1",
            "block:compare": "10.2", "assembly:overlap": "12.2",
            "degree:theorem": "13.2", "boundary:theorem": "14.1"}


def require(value, message):
    if not value:
        raise SystemExit(message)


def whitespace(s):
    return re.sub(r"\s+", "", s)


def localize(s):
    # Only prose inside displays is translated. Keep all mathematical tokens.
    for zh, en in (
        (r"\text{其余情形}", r"\text{otherwise}"),
        (r"\text{次数}", r"\text{degree}"),
        (r"\text{条件}", r"\text{condition}"),
        (r"X_4\text{ 上的非零次数}", r"\text{nonzero degrees on }X_4"),
        (r"\text{在 }\mathcal{D}'(X_k)\text{ 中}", r"\text{in }\mathcal{D}'(X_k)"),
    ):
        s = s.replace(zh, en)
    return whitespace(s)


def match_sources():
    en = {x.name for x in (TEX / "en").glob("*.tex")}
    zh = {x.name for x in (TEX / "zh").glob("*.tex")}
    require(en == zh, "The lists of bilingual source files differ")
    used = re.findall(r"\\input\{\\languagefolder/([^}]+)\}",
                      (TEX / "paper.tex").read_text() + (TEX / "significance.tex").read_text())
    require(sorted(name + ".tex" for name in used) == sorted(en), "Unmatched included source")
    marks, inline, displays = [], 0, 0
    for name in sorted(en):
        a, b = ((TEX / lang / name).read_text() for lang in ("en", "zh"))
        require(ENV.findall(a) == ENV.findall(b), f"Environment mismatch in {name}")
        require(len(a.splitlines()) == len(b.splitlines()), f"Paragraph mismatch in {name}")
        for line, (x, y) in enumerate(zip(a.splitlines(), b.splitlines()), 1):
            place = f"{name} at line {line}"
            require(Counter(MARKS.findall(x)) == Counter(MARKS.findall(y)),
                    "Reference mismatch in " + place)
            require(Counter(map(whitespace, INLINE.findall(x))) ==
                    Counter(map(whitespace, INLINE.findall(y))), "Inline mismatch in " + place)
        require(list(map(localize, DISPLAY.findall(a))) == list(map(localize, DISPLAY.findall(b))),
                f"Displayed formula mismatch in {name}")
        marks.extend(MARKS.findall(a))
        inline += len(INLINE.findall(a))
        displays += len(DISPLAY.findall(a))
    labels = [v for k, v in marks if k == "label"]
    require(len(labels) == len(set(labels)), "Duplicate source label")
    refs = {v for k, v in marks if k in ("ref", "eqref")}
    require(not refs.difference(labels), "Undefined reference key")
    citations = {j.strip() for k, v in marks if k == "cite" for j in v.split(",")}
    items = re.findall(r"\\bibitem\{([^}]+)\}", (TEX / "reference.tex").read_text())
    require(len(items) == len(citations) and set(items) == citations, "Citation key mismatch")
    print(f"{len(en)} parallel files per language, {inline} inline expressions, "
          f"{displays} displays, {len(labels)} labels and {len(items)} references agree")
    return set(labels)


def inspect_pdf(path):
    info = subprocess.check_output(["pdfinfo", str(path)], text=True)
    require(not re.search(r"^Author:[ \t]*\S", info, re.M), f"Unexpected author in {path.name}")
    front = (TEX / (path.stem + ".tex")).read_text()
    for key in ("Title", "Subject"):
        expected = re.search(r"\\def\\" + key + r"Text\{([^}]+)\}", front)
        actual = re.search(r"^" + key + r":[ \t]*(.+)$", info, re.M)
        require(expected and actual and expected[1] == actual[1].strip(),
                f"Metadata mismatch for {key} in {path.name}")
    title = re.search(r"^Title:\s*(.+)$", info, re.M)
    require(title and title[1].strip(), f"No title for {path.name}")
    pages = int(re.search(r"^Pages:\s+(\d+)$", info, re.M)[1])
    require(pages > 0, f"No pages in {path.name}")
    content = subprocess.check_output(["pdftotext", "-enc", "UTF-8", str(path), "-"], text=True)
    urls = subprocess.check_output(["pdfinfo", "-url", str(path)], text=True)
    source = (TEX / "reference.tex" if path.stem.startswith("paper")
              else TEX / path.stem[-2:] / "significance.tex").read_text()
    expected_urls = set(re.findall(r"\\href\{([^}]+)\}", source))
    expected_urls.update("https://arxiv.org/abs/" + slug for slug in
                         re.findall(r"\\arxivlink\{([^}]+)\}", source))
    targets = {row.split()[-1] for row in urls.splitlines()[1:] if row.strip()}
    require(targets == expected_urls and all(t.startswith(("https://doi.org/", "https://arxiv.org/"))
                                            for t in targets), f"Check PDF links in {path.name}")
    require(not re.search(r"(?:file:/{2,}|/(?:Users|home|private|tmp)/|[a-zA-Z]:\\Users\\|\ufffd|\?\?)",
                          info + content + urls), f"Local path or unresolved text in {path.name}")
    if path.stem.startswith("paper"):
        require("Fritzsch" in content and "Uhlenbeck" in content, "Missing bibliography text")
        require("14.1" in content, "Concluding theorem missing")
    for number in ("6.1", "7.1", "13.2", "14.1"):
        require(number in content, f"Missing cross-language number {number} in {path.name}")
    print(f"{path.name}   {pages} pages   {len(targets)} URLs   {title[1]}")


def inspect_delivery(poppler):
    rows = [line.split() for line in (PDF / "SHA256SUMS").read_text().splitlines()]
    require(sorted(f for _, f in rows) == sorted(name + ".pdf" for name in DOCS),
            "Expected exactly the four PDF digests")
    for digest, name in rows:
        path = PDF / name
        require(sha256(path.read_bytes()).hexdigest() == digest, "PDF digest mismatch for " + name)
        if poppler:
            inspect_pdf(path)
    print("Four distributed PDF digests agree")


def inspect_build(folder, labels, poppler):
    numbers = []
    for name in DOCS:
        for suffix in (".log", ".aux", ".pdf"):
            require((folder / (name + suffix)).is_file(), f"Incomplete build for {name}")
        log = (folder / (name + ".log")).read_text(errors="replace")
        issue = BUILD_ISSUE.search(log)
        require(issue is None and "Output written on" in log, f"Check the log for {name}: {issue}")
        if name.startswith("paper"):
            values = dict(LABELS.findall((folder / (name + ".aux")).read_text()))
            require(set(values) == labels, f"Unresolved or extra labels for {name}")
            require(all(values[k] == v for k, v in EXPECTED.items()), "Theorem numbers changed")
            numbers.append(values)
        if poppler:
            inspect_pdf(folder / (name + ".pdf"))
    require(numbers[0] == numbers[1], "Numbering differs between languages")
    print(f"Four final logs clean, {len(numbers[0])} numbered anchors agree")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aux", type=Path, help="directory holding four complete latexmk builds")
    parser.add_argument("--poppler", action="store_true", help="also use pdfinfo and pdftotext")
    args = parser.parse_args()
    labels = match_sources()
    inspect_delivery(args.poppler)
    if args.aux:
        inspect_build(args.aux, labels, args.poppler)


if __name__ == "__main__":
    main()
