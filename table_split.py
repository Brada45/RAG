import re

CAPTION_RE = re.compile(r"^Table\s+\d+\.?\s+.+")
SEPARATOR_RE = re.compile(r"^\|[\s:|-]+\|$")
EMPTY_VALUES = {"", "-", "–"}
# naslov vrijedi samo ako tabela počinje unutar ovoliko nepraznih redova iza njega
MAX_CAPTION_DISTANCE = 3


def _split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _row_to_text(caption: str, headers: list[str] | None, cells: list[str]) -> str:
    if headers and len(headers) == len(cells):
        pairs = [f"{h}: {c}" for h, c in zip(headers, cells) if c not in EMPTY_VALUES]
    else:
        pairs = [c for c in cells if c not in EMPTY_VALUES]
    text = "; ".join(pairs)
    # redovi sadržaja (". . . . 22") nemaju korisnu informaciju
    if not text or ". . ." in text:
        return ""
    return f"[{caption}] {text}" if caption else text


def split_tables(markdown: str) -> tuple[str, list[str]]:
    """Vraća (tekst bez tabela, lista redova tabela).

    Svaki red tabele postaje samostalan tekst s naslovom tabele i nazivima stupaca.
    """
    lines = markdown.splitlines()
    prose: list[str] = []
    rows: list[str] = []
    caption = ""
    distance = 0
    last_headers: list[str] | None = None
    i = 0

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped.startswith("|"):
            if CAPTION_RE.match(stripped):
                caption, distance = stripped, 0
            elif stripped:
                distance += 1
            prose.append(line)
            i += 1
            continue

        block = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            block.append(lines[i].strip())
            i += 1

        table_caption = caption if distance <= MAX_CAPTION_DISTANCE else ""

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
            text = _row_to_text(table_caption, headers, cells)
            if text:
                rows.append(text)

        distance = MAX_CAPTION_DISTANCE + 1

    return "\n".join(prose), rows
