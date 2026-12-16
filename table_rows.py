import re

CAPTION_RE = re.compile(r"^Table\s+\d+\.?\s+.+")
SEPARATOR_RE = re.compile(r"^\|[\s:|-]+\|$")
EMPTY_VALUES = {"", "-", "–"}


def _split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _row_to_text(caption: str, headers: list[str] | None, cells: list[str]) -> str:
    if headers and len(headers) == len(cells):
        pairs = [f"{h}: {c}" for h, c in zip(headers, cells) if c not in EMPTY_VALUES]
    else:
        pairs = [c for c in cells if c not in EMPTY_VALUES]
    prefix = f"[{caption}] " if caption else ""
    return prefix + "; ".join(pairs)


def tables_to_rows(markdown: str) -> str:
    """Pretvara markdown tabele u tekst gdje svaki red nosi naslov tabele i nazive stupaca."""
    lines = markdown.splitlines()
    out: list[str] = []
    caption = ""
    last_headers: list[str] | None = None
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if CAPTION_RE.match(stripped):
            caption = stripped

        if not stripped.startswith("|"):
            out.append(line)
            i += 1
            continue

        block = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i].strip())
            i += 1

        headers = None
        body = block
        if len(block) > 1 and SEPARATOR_RE.match(block[1]):
            headers = _split_row(block[0])
            last_headers = headers
            body = block[2:]
        elif last_headers and len(_split_row(block[0])) == len(last_headers):
            # nastavak tabele s prethodne stranice nema zaglavlje
            headers = last_headers

        previous_first = ""
        for row in body:
            if SEPARATOR_RE.match(row):
                continue
            cells = _split_row(row)
            # spojene ćelije: prazna prva ćelija nasljeđuje vrijednost iz reda iznad
            if cells and cells[0] in EMPTY_VALUES:
                cells[0] = previous_first
            elif cells:
                previous_first = cells[0]
            text = _row_to_text(caption, headers, cells)
            if text:
                out.append(text)
                out.append("")

    return "\n".join(out)
