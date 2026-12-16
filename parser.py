import os
import re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

# =====================================================
# INPUT FOLDERI
# =====================================================

INPUT_FOLDERS = [
    "rezultati_base",
    "rezultati_bge-m3",
    "rezultati_small"
]

GLOBAL_OUTPUT = "analiza_rezultata.docx"

# =====================================================
# POMOCNE FUNKCIJE
# =====================================================

def extract_value(pattern, text, default="N/A"):
    match = re.search(pattern, text, re.MULTILINE)
    return match.group(1).strip() if match else default


def extract_question_block(text, question_number):
    pattern = rf"PITANJE {question_number}(.*?)(?=PITANJE {question_number + 1}|ZAVRSNA STATISTIKA)"
    match = re.search(pattern, text, re.DOTALL)
    return match.group(1) if match else ""


def extract_best_score(question_block):
    match = re.search(r"Score:\s*([0-9.]+)", question_block)
    return match.group(1) if match else "N/A"


def extract_answer(question_block):
    match = re.search(
        r"=== GEMMA ANSWER ===\s*(.*?)\s*Vrijeme za pitanje:",
        question_block,
        re.DOTALL
    )

    if match:
        answer = match.group(1).strip()
        if "I could not find the answer" in answer:
            return "Bez odgovora"
        return answer.replace("\n", " ")

    return "Bez odgovora"


def extract_question_time(question_block):
    match = re.search(r"Vrijeme za pitanje:\s*([0-9.]+)", question_block)
    return match.group(1) if match else "N/A"


# =====================================================
# GLAVNA OBRADA JEDNOG FOLDERA
# =====================================================

def process_folder(folder, global_doc):

    local_doc = Document()

    title_text = f"Analiza rezultata - {folder}"

    for doc in [global_doc, local_doc]:
        title = doc.add_heading(title_text, level=1)
        title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    grouped_files = {}

    txt_files = sorted([
        f for f in os.listdir(folder) if f.endswith(".txt")
    ])

    for filename in txt_files:
        base_key = re.sub(r"_run_\d+\.txt", "", filename)

        if base_key not in grouped_files:
            grouped_files[base_key] = []

        grouped_files[base_key].append(os.path.join(folder, filename))

    # =====================================================
    # SORTIRANJE KONFIGURACIJA (KLJUČNI DIO)
    # =====================================================

    CHUNK_ORDER = [128, 256, 512, 1024, 2048]
    OVERLAP_ORDER = ["10%", "15%", "20%", "25%", "30%"]

    sorted_configs = []

    for config_name, files in grouped_files.items():

        first_file = sorted(files)[0]

        with open(first_file, "r", encoding="utf-8") as f:
            text = f.read()

        chunk_size = int(
            extract_value(r"Chunk size:\s*(\d+)", text, "999999")
        )

        overlap_pct = extract_value(
            r"Overlap percentage:\s*(\d+%)",
            text,
            "999%"
        )

        chunk_index = CHUNK_ORDER.index(chunk_size) if chunk_size in CHUNK_ORDER else 999
        overlap_index = OVERLAP_ORDER.index(overlap_pct) if overlap_pct in OVERLAP_ORDER else 999

        sorted_configs.append((
            chunk_index,
            overlap_index,
            config_name,
            files,
            chunk_size,
            overlap_pct
        ))

    sorted_configs.sort()

    # =====================================================
    # CONFIG LOOP
    # =====================================================

    for _, _, config_name, files, chunk_size, overlap_pct in sorted_configs:

        files = sorted(files)

        first_file = files[0]
        with open(first_file, "r", encoding="utf-8") as f:
            text = f.read()

        total_chunks = extract_value(r"Ukupno chunkova:\s*(\d+)", text)

        MODEL_NAMES = {
            "rezultati_small": "bge-small-en-v1.5",
            "rezultati_base": "bge-base-en-v1.5",
            "rezultati_bge-m3": "bge-m3"
        }

        folder_name = os.path.basename(folder)
        model_name = MODEL_NAMES.get(folder_name, "unknown-model")

        def add_header(doc):
            p1 = doc.add_paragraph()
            r1 = p1.add_run(f"Generisanjem se dobije {total_chunks} chunkova")
            r1.bold = True

            p2 = doc.add_paragraph()
            r2 = p2.add_run(f"{chunk_size}-{model_name} {overlap_pct}")
            r2.bold = True

        for doc in [global_doc, local_doc]:
            add_header(doc)

        num_runs = len(files)

        def add_table(doc):

            table = doc.add_table(rows=6, cols=num_runs + 1)
            table.style = "Table Grid"

            table.cell(0, 0).text = ""

            for i in range(num_runs):
                table.cell(0, i + 1).text = f"{i + 1}."

            row_names = [
                "vrijeme",
                "Odgovor 1",
                "Odgovor 2",
                "Odgovor 3",
                "Preciznost\nnajblizeg\nchunka za\ni vrijeme embeddinga\nza odgovore"
            ]

            for i, name in enumerate(row_names):
                table.cell(i + 1, 0).text = name

            for col, filepath in enumerate(files, start=1):

                with open(filepath, "r", encoding="utf-8") as f:
                    text = f.read()

                embedding_time = extract_value(r"Vrijeme embeddinga:\s*([0-9.]+)", text)

                q1_block = extract_question_block(text, 1)
                q2_block = extract_question_block(text, 2)
                q3_block = extract_question_block(text, 3)

                q1_answer = extract_answer(q1_block)
                q2_answer = extract_answer(q2_block)
                q3_answer = extract_answer(q3_block)

                q1_score = extract_best_score(q1_block)
                q2_score = extract_best_score(q2_block)
                q3_score = extract_best_score(q3_block)

                q1_time = extract_question_time(q1_block)
                q2_time = extract_question_time(q2_block)
                q3_time = extract_question_time(q3_block)

                table.cell(1, col).text = embedding_time
                table.cell(2, col).text = q1_answer
                table.cell(3, col).text = q2_answer
                table.cell(4, col).text = q3_answer
                table.cell(5, col).text = (
                    f"Q1: {q1_score} | {q1_time}s\n"
                    f"Q2: {q2_score} | {q2_time}s\n"
                    f"Q3: {q3_score} | {q3_time}s"
                )

            for row in table.rows:
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        paragraph.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
                        for run in paragraph.runs:
                            run.font.size = Pt(10)

        for doc in [global_doc, local_doc]:
            add_table(doc)
            doc.add_paragraph("\n")

    return local_doc


# =====================================================
# MAIN
# =====================================================

global_doc = Document()

local_docs = {}

for folder in INPUT_FOLDERS:
    local_docs[folder] = process_folder(folder, global_doc)

global_doc.save(GLOBAL_OUTPUT)

for folder, doc in local_docs.items():
    doc.save(f"analiza_rezultata_{folder}.docx")

print("✔ Gotovo: generisan globalni i individualni Word izvještaj")