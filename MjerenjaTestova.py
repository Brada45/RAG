from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import ollama

from pathlib import Path
import time
import sys

# =========================
# CONFIG
# =========================

PDF_LOCATION = "./dokumentacija"

# NOVI EMBEDDING MODEL
EMBED_MODEL_NAME = "BAAI/bge-small-en-v1.5"

OLLAMA_MODEL = "gemma4:e2b"

OUTPUT_DIR= "./rezultati_small"

# CHUNK SIZE VRIJEDNOSTI
CHUNK_SIZES = [
    128,
    256,
    512,
    1024,
    2048
]

# OVERLAP PROCENTI
OVERLAP_PERCENTAGES = [
    0.10,
    0.15,
    0.20,
    0.25,
    0.30
]

# AUTOMATSKO GENERISANJE TEST CONFIGS
TEST_CONFIGS = []

for chunk_size in CHUNK_SIZES:

    for percentage in OVERLAP_PERCENTAGES:

        overlap = int(chunk_size * percentage)

        TEST_CONFIGS.append({
            "chunk_size": chunk_size,
            "chunk_overlap": overlap,
            "overlap_percentage": int(percentage * 100)
        })

# KOLIKO PUTA SE IZVRSAVA SVAKI PAR
RUNS_PER_CONFIG = 5

# PITANJA
QUESTIONS = [
    "Which color is LD3 led diode.",
    "Which color is LD2 led diode.",
    "Which pins numbers are used for USART3_RX and USART3_TX communication."
]

# OUTPUT FOLDER
OUTPUT_DIR = Path(OUTPUT_DIR)
OUTPUT_DIR.mkdir(exist_ok=True)

# =========================
# EMBEDDING MODEL
# =========================

print("Ucitam embedding model...")

embed_model = HuggingFaceEmbedding(
    model_name=EMBED_MODEL_NAME
)

# =========================
# LOAD PDF FILES
# =========================

print("Ucitam PDF dokumente...")

loader = PyPDFDirectoryLoader(PDF_LOCATION)
documents = loader.load()

print(f"Broj dokumenata: {len(documents)}")

# =========================
# OLLAMA FUNCTION
# =========================

def ask_gemma(context, question):

    prompt = f"""
You are a technical assistant.

Answer ONLY using the provided context.

If answer does not exist in context say:
"I could not find the answer in the provided context."

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]

# =========================
# SINGLE EXECUTION
# =========================

def run_test(
    config_id,
    iteration,
    chunk_size,
    chunk_overlap,
    overlap_percentage
):

    filename = (
        f"config_{config_id}"
        f"_cs_{chunk_size}"
        f"_ov_{overlap_percentage}pct"
        f"_run_{iteration}.txt"
    )

    output_file = OUTPUT_DIR / filename

    original_stdout = sys.stdout

    with open(output_file, "w", encoding="utf-8") as f:

        sys.stdout = f

        print("=" * 100)
        print(f"CONFIG {config_id} | RUN {iteration}")
        print("=" * 100)

        print(f"Chunk size: {chunk_size}")
        print(f"Chunk overlap: {chunk_overlap}")
        print(f"Overlap percentage: {overlap_percentage}%")

        total_start = time.perf_counter()

        # =========================
        # CHUNKING
        # =========================

        chunking_start = time.perf_counter()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

        chunks = splitter.split_documents(documents)

        chunking_end = time.perf_counter()

        print(
            f"\nVrijeme chunkinga: "
            f"{chunking_end - chunking_start:.6f} sekundi"
        )

        # =========================
        # CLEAN CHUNKS
        # =========================

        clean_chunks = []

        for chunk in chunks:

            text = chunk.page_content.strip()

            if len(text) < 30:
                continue

            source = chunk.metadata.get("source", "Unknown")

            formatted_text = f"""
SOURCE: {source}

{text}
"""

            chunk.page_content = formatted_text
            clean_chunks.append(chunk)

        print(f"Ukupno chunkova: {len(clean_chunks)}")

        # =========================
        # EMBEDDINGS
        # =========================

        embedding_start = time.perf_counter()

        chunk_texts = [c.page_content for c in clean_chunks]

        chunk_embeddings = [
            embed_model.get_text_embedding(text)
            for text in chunk_texts
        ]

        embedding_end = time.perf_counter()

        print(
            f"Vrijeme embeddinga: "
            f"{embedding_end - embedding_start:.6f} sekundi"
        )

        # =========================
        # QUESTIONS
        # =========================

        for question_id, query in enumerate(QUESTIONS, start=1):

            print("\n")
            print("#" * 100)
            print(f"PITANJE {question_id}")
            print("#" * 100)

            print(f"\nQUESTION:")
            print(query)

            question_start = time.perf_counter()

            # QUERY EMBEDDING
            query_embedding = embed_model.get_text_embedding(query)

            # COSINE SIMILARITY
            scores = cosine_similarity(
                [query_embedding],
                chunk_embeddings
            )[0]

            # TOP K
            top_k = 3
            top_indices = np.argsort(scores)[-top_k:][::-1]

            # CONTEXT
            context_parts = []

            print("\n=== TOP RELEVANT CHUNKS ===\n")

            for idx in top_indices:

                score = scores[idx]
                text = chunk_texts[idx]

                print(f"Score: {score:.4f}")
                print(text[:800])
                print("-" * 50)

                context_parts.append(text)

            context = "\n\n".join(context_parts)

            # OLLAMA
            answer = ask_gemma(context, query)

            question_end = time.perf_counter()

            print("\n=== GEMMA ANSWER ===\n")
            print(answer)

            print(
                f"\nVrijeme za pitanje: "
                f"{question_end - question_start:.6f} sekundi"
            )

        total_end = time.perf_counter()

        print("\n")
        print("=" * 100)
        print("ZAVRSNA STATISTIKA")
        print("=" * 100)

        print(
            f"Ukupno vrijeme izvrsavanja: "
            f"{total_end - total_start:.6f} sekundi"
        )

        sys.stdout = original_stdout

    print(f"Zavrseno -> {output_file}")

# =========================
# MAIN
# =========================

if __name__ == "__main__":

    print("\nUkupan broj konfiguracija:")
    print(len(TEST_CONFIGS))

    for config_id, config in enumerate(TEST_CONFIGS, start=1):

        chunk_size = config["chunk_size"]
        chunk_overlap = config["chunk_overlap"]
        overlap_percentage = config["overlap_percentage"]

        print("\n" + "=" * 100)
        print(f"POKRECEM CONFIG {config_id}")
        print(
            f"Chunk Size={chunk_size} | "
            f"Overlap={overlap_percentage}% "
            f"({chunk_overlap})"
        )
        print("=" * 100)

        for iteration in range(1, RUNS_PER_CONFIG + 1):

            run_test(
                config_id=config_id,
                iteration=iteration,
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
                overlap_percentage=overlap_percentage
            )

    print("\nSVA TESTIRANJA SU ZAVRSENA")