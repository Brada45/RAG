from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings, StorageContext, load_index_from_storage
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.node_parser import SimpleNodeParser
import os
import re

import time


from docling.document_converter import DocumentConverter
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter
from table_split import split_tables
from llama_index.core.schema import TextNode

PDF_DIR="dokumentacija"
SPLIT_DIR = "dokumentacija_split"
MD_DIR="dokumentacija_md"

start=time.perf_counter()

# 🔥 BITNO – lokalni embedding
Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)
STORAGE_DIR = "./storage_bge-small_rows2"

# 1️⃣ Split-anje PDF-ova na manje dijelove
def split_pdfs(input_dir: str, output_dir: str, batch_size: int = 10):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    for input_pdf in input_dir.glob("*.pdf"):
        reader = PdfReader(str(input_pdf))
        total_pages = len(reader.pages)
        for i in range(0, total_pages, batch_size):
            writer = PdfWriter()
            for page in reader.pages[i:i+batch_size]:
                writer.add_page(page)
            part_number = i // batch_size + 1
            out_file = output_dir / f"{input_pdf.stem}_part{part_number}.pdf"
            with open(out_file, "wb") as f:
                writer.write(f)
            print(f"📄 Napravljen: {out_file.name} ({i+1}-{min(i+batch_size, total_pages)} stranica)")



def convert_pdfs_to_markdown(pdf_dir: str, md_dir: str):
    pdf_dir = Path(pdf_dir)
    md_dir = Path(md_dir)
    md_dir.mkdir(parents=True, exist_ok=True)

    converter = DocumentConverter()
    

    for pdf_file in pdf_dir.glob("*.pdf"):
        md_file = md_dir / f"{pdf_file.stem}.md"

        # preskoči ako već postoji
        if md_file.exists():
            continue

        print(f"📄 Konvertujem {pdf_file.name} → Markdown")

        result = converter.convert(str(pdf_file))
        markdown = result.document.export_to_markdown()

        md_file.write_text(markdown, encoding="utf-8")


if os.path.exists(STORAGE_DIR):
    print("Učitavanje postojećeg indeksa...\n")
    storage_context = StorageContext.from_defaults(persist_dir=STORAGE_DIR)
    index = load_index_from_storage(storage_context)
else:
    print("Kreiranje novog indeksa...\n")
    if not os.path.exists(SPLIT_DIR):
        print(f"Split-anje PDF-ova u {SPLIT_DIR}...")
        split_pdfs(PDF_DIR, SPLIT_DIR, batch_size=10)
    if not os.path.exists(MD_DIR):
        print(f"Konvertovanje PDF-ova u Markdown ({MD_DIR})...")
        convert_pdfs_to_markdown(SPLIT_DIR, MD_DIR)

     # Sada učitaj markdown fajlove
    if not os.path.exists(MD_DIR) or len(os.listdir(MD_DIR)) == 0:
        exit(1)

    documents = SimpleDirectoryReader(MD_DIR,required_exts=[".md"]).load_data()
    if not documents:
        print("Nema učitanih dokumenata!")
        exit(1)
    
    # Redovi tabela su zasebni čvorovi (jedan red = jedan zapis s nazivima stupaca)
    table_nodes = []
    for doc in documents:
        prose, rows = split_tables(doc.text)
        doc.set_content(prose)
        table_nodes += [TextNode(text=r, metadata=doc.metadata) for r in rows]

    parser = SimpleNodeParser(
        chunk_size=512,      # 🔥 manji chunk
        chunk_overlap=102     # malo preklapanje
    )
    nodes = parser.get_nodes_from_documents(documents) + table_nodes
    index = VectorStoreIndex(nodes)    
    index.storage_context.persist(persist_dir=STORAGE_DIR)


end=time.perf_counter()

print(f"Trajanje: {end - start:.6f} sekundi")

print("Kreiranje LLM-a mistral...\n")
# LLM
llm_mistral = Ollama(model="gemma4:e2b", request_timeout=300.0)

# query engine
query_engine_mistral = index.as_query_engine(llm=llm_mistral, similarity_top_k=8)

# query engine
while(True):
    prompt=input("Postavite pitanje: ")
    if(prompt.lower() == "exit"):
        break
    try:
        response = query_engine_mistral.query(prompt)
        print("Odgovor mistral:\n")
        print(response)
    except TimeoutError:
        print("Query timeout")
        response = "System timeout"
    except Exception as e:
        print(f"Unexpected error: {e}")
        response = f"Error: {e}"
    