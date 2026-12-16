from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings, StorageContext, load_index_from_storage
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.node_parser import SimpleNodeParser
import os

import time

start=time.perf_counter()

# 🔥 BITNO – lokalni embedding
Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)

if os.path.exists("./storage"):
    print("Učitavanje postojećeg indeksa...\n")
    storage_context = StorageContext.from_defaults(persist_dir="./storage")
    index = load_index_from_storage(storage_context)
else:
    print("Kreiranje novog indeksa...\n")
    documents = SimpleDirectoryReader("dokumentacija").load_data()
    parser = SimpleNodeParser(
        chunk_size=1024,      # 🔥 manji chunk
        chunk_overlap=307     # malo preklapanje
    )
    nodes = parser.get_nodes_from_documents(documents)
    index = VectorStoreIndex(nodes)    
    index.storage_context.persist(persist_dir="./storage")


end=time.perf_counter()

print(f"Trajanje: {end - start:.6f} sekundi")

print("Kreiranje LLM-a mistral...\n")
# LLM
llm_mistral = Ollama(model="gemma4:e2b", request_timeout=300.0)

# query engine
query_engine_mistral = index.as_query_engine(llm=llm_mistral, similarity_top_k=2)

# query engine
while(True):
    prompt=input("Postavite pitanje: ")
    if(prompt.lower() == "exit"):
        break
    response = query_engine_mistral.query(prompt)
    print("Odgovor mistral:\n")
    print(response)
    