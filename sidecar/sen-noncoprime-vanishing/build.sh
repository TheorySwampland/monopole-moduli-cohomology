#!/bin/sh
# Portable build of one document at a time. The four distributed PDFs are unchanged.
set -eu
cd "$(dirname "$0")/tex"
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
: "${TEX_BUILD_LOCK:=}"
build_one() {
    case "$1" in
        paper-en|paper-zh|significance-en|significance-zh) ;;
        *) printf 'Unknown document %s\n' "$1" >&2; exit 2 ;;
    esac
    set -- latexmk -norc -xelatex -outdir=.aux/portable -interaction=nonstopmode \
        -halt-on-error -file-line-error '-usepretex=\def\PortableTheorem{1}' "$1.tex"
    if [ -n "$TEX_BUILD_LOCK" ]; then
        "$(command -v lockf)" -k "$TEX_BUILD_LOCK" "$(command -v nice)" -n 12 "$@"
    else
        "$@"
    fi
}
if [ "$#" -eq 0 ]; then
    set -- paper-en paper-zh significance-en significance-zh
fi
for name in "$@"; do build_one "$name"; done
