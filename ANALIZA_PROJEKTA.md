# 📊 DETALJNO ANALIZA LLM PROJEKTA

## 📁 STRUKTURA PROJEKTA

```
llm/
├── dokumentacija/          # PDF-ovi za testiranje
├── rezultati_base/         # Rezultati sa bge-base-en-v1.5 modelom
├── rezultati_bge-m3/       # Rezultati sa bge-m3 modelom
├── rezultati_small/        # Rezultati sa bge-small-en-v1.5 modelom
├── analiza_output/         # Generisani grafici i statistika
├── main.py                 # Glavna aplikacija sa LlamaIndex
├── PDFtoIndex.py           # Multimodalni embedding (tekst + slike)
├── CompletePageEmbeding.py # Alternativni approach
├── MjerenjaTestova.py      # Testiranje raznih chunk konfiguracija
├── kreiranje_grafika.py    # Analiza rezultata i grafici
├── parser.py               # Parsiranje rezultata u Word
├── requirements.txt        # Zavisnosti
└── venv/                   # Virtual environment
```

---

## 🎯 ŠTAT JE URAĐENO (PO FAJLOVIMA)

### 1. **MjerenjaTestova.py** ✅ KOMPLETNO
**Svrha:** Testiranje RAG sistema sa različitim konfiguracijama

**Šta je urađeno:**
- ✅ Učitavanje PDF dokumenata (STM32H745 dokumentacija)
- ✅ Chunking sa varijabilnim veličinama (128, 256, 512, 1024, 2048)
- ✅ Varijabilni overlap (10%, 15%, 20%, 25%, 30%)
- ✅ Embedding sa tri različita modela:
  - BAAI/bge-base-en-v1.5
  - BAAI/bge-m3
  - BAAI/bge-small-en-v1.5
- ✅ Cosine similarity za pronalaženje relevantnih chunka
- ✅ LLM integracija (Gemma4 preko Ollama)
- ✅ 5 pokretanja po konfiguraciji (ukupno 25 config × 5 pokretanja = 125 testova)
- ✅ Mjerenje vremena: embedding + query response
- ✅ Testiranje na 3 pitanja o STM32H745 mikrokontroleru

**Konfiguracijske varijable:**
- `CHUNK_SIZES = [128, 256, 512, 1024, 2048]`
- `OVERLAP_PERCENTAGES = [0.10, 0.15, 0.20, 0.25, 0.30]`
- `RUNS_PER_CONFIG = 5`
- `QUESTIONS = 3` (o LD diodama i UART pinovima)

**Rezultati:** Generiše `.txt` fajlove u `rezultati_*` folderima

---

### 2. **kreiranje_grafika.py** ✅ KOMPLETNO
**Svrha:** Analiza svih rezultata i vizuelizacija

**Šta je urađeno:**
- ✅ Parsiranje svih `.txt` rezultata
- ✅ Ekstraktovanje: chunk_size, overlap, embedding_time, score, accuracy
- ✅ Generisanje CSV statistike (top 10 konfiguracija)
- ✅ Analiza failure rate-a po modelu
- ✅ Analiza stabilnosti (standardna devijacija)
- ✅ Konzistentnost odgovora
- ✅ 8 grafika:
  1. **score_po_modelu.png** - Prosječan score po embedding modelu
  2. **chunk_vs_score.png** - Odnos veličine chunka i score-a
  3. **score_distribution_*.png** (3x) - Distribucija score-a sa stdev po modelu
  4. **failure_rate_po_modelu.png** - Procenat neuspješnih odgovora
  5. **avg_score_question_chunk_*.png** (3x) - Score po pitanju i chunk size
  6. **answer_distribution_model_question.png** - Različiti odgovori po konfiguraciji
  7. **accuracy_chunk_question_*.png** (3x) - Accuracy % po chunk size i pitanju

---

### 3. **parser.py** ✅ KOMPLETNO
**Svrha:** Konverzija rezultata u Word dokumente

**Šta je urađeno:**
- ✅ Parsiranje `.txt` fajlova sa rezultatima
- ✅ Sortiranje konfiguracija po chunk size i overlap
- ✅ Kreiranje tabela sa podacima:
  - Vrijeme embeddinga
  - Odgovori (Q1, Q2, Q3)
  - Score i vrijeme za svako pitanje
- ✅ Generisanje 4 Word dokumenta:
  - `analiza_rezultata.docx` - Globalni pregled svih modela
  - `analiza_rezultata_rezultati_base.docx` - Detalji za bge-base
  - `analiza_rezultata_rezultati_bge-m3.docx` - Detalji za bge-m3
  - `analiza_rezultata_rezultati_small.docx` - Detalji za bge-small

**Formatiranje:**
- Tabelarni prikaz sa centriranim tekstom
- Veličina fonta: 10pt
- Naslovnice po nivou (H1)

---

### 4. **main.py** ⚠️ NEKOMPLETNO
**Svrha:** Interaktivni RAG sistem za upite

**Šta je urađeno:**
- ✅ VectorStore index kreiranje/učitavanje
- ✅ HuggingFace embedding (all-MiniLM-L6-v2)
- ✅ LlamaIndex integracija
- ✅ Ollama LLM integracija (Gemma4)
- ✅ Query engine sa top_k=2

**Šta NEDOSTAJE:**
- ❌ Dokumentacija konverzije (`.convert_pdfs_to_markdown` je okomentarisana)
- ❌ Nedostaje `dokumentacija_md/` folder sa .md fajlovima
- ❌ Nema error handling-a
- ❌ Storage indeks nije optimizovan (chunk_size=300 je premali)
- ❌ Nema logging-a
- ❌ timeout od 300s je previše (dovodi do viseća stanja)

---

### 5. **PDFtoIndex.py** ✅ KOMPLETNO ALI NEOPTIMIZOVANO
**Svrha:** Multimodalni embedding - tekst + slike

**Šta je urađeno:**
- ✅ Ekstrakcija teksta iz PDF-a (fitz)
- ✅ Ekstrakcija slika iz PDF-a
- ✅ OCR od slika (pytesseract)
- ✅ Embedding sa dva modela:
  - Text: BAAI/bge-base-en-v1.5
  - Images: CLIP (ViT-B-32)
- ✅ FAISS indeksi za brzo pretraživanje
- ✅ Pronalaženje slika i teksta po upitu

**Problemi:**
- ❌ **KRITIČNO:** `pytesseract` zahteva instalaciju Tesseract OCR programa na sistemu
- ❌ FAISS indeksi nisu sačuvani na disk (L2 rastojanje je spora)
- ❌ Bez batch processing-a - memorija se puni
- ❌ Nema normalizma embeddinga (trebalo by cosine similarity umjesto L2)
- ❌ Nema filtera za male/prazne čunkove
- ❌ Test query je hardkodirani ("LD2 led diode")

---

### 6. **CompletePageEmbeding.py** ✅ FUNKCIONALNO
**Svrha:** Alternativa main.py sa malom veličinom chunk-a

**Šta je urađeno:**
- ✅ Učitavanje iz markdown fajlova
- ✅ Node parser sa configom
- ✅ Embedding i indexing
- ✅ Query engine

**Razlike od main.py:**
- Koristi `bge-small-en-v1.5` umjesto default
- chunk_size=1024, chunk_overlap=307 (umjesto 300/50)
- Učitava iz `dokumentacija/` umjesto `dokumentacija_md/`

**Problem:**
- ❌ Duplira main.py logiku - nepotrebno
- ❌ Nema razlike u rezultatima (oba koriste iste PDF-ove)

---

## 📈 ANALIZA REZULTATA IZ GRAFIKA

### **Ključni nalazi:**

#### 1. **Score po Modelu** 📊
- **bge-small-en-v1.5:** 0.74 (NAJBOLJI)
- **bge-base-en-v1.5:** 0.68
- **bge-m3:** 0.52 (NAJGORI)

**Zaključak:** Mali model je paradoksalno najbolji! Vjerovato jer je fine-tuned na manje texte.

#### 2. **Chunk Size vs Score** 📉
Veći chunk-ovi = viši score
- 128: 0.677
- 256: 0.670
- 512: 0.659
- 1024: 0.650
- **2048: 0.639** (najniži score!)

**Problem:** Premali chunk-ovi sadrže kontekst, ali veći chunk-ovi dodaju šum.

#### 3. **Failure Rate** ❌
- **bge-m3:** 32% (bez odgovora)
- **small:** 40%
- **base:** 50% (NAJVEĆI PROBLEM!)

**Root cause:** base model ima problema sa pronalaženjem relevantnih chunka.

#### 4. **Accuracy** ✅
- Q1 (LD3 boja): ~50%
- Q2 (LD2 boja): ~50%
- Q3 (UART pinovi): ~30-50% (najteže)

**Zaključak:** Model ima problema sa pronalaženjem specifičnih pinova/boja.

---

## 🔧 ŠTAT TREBA POPRAVITI

### **PRIORITET 1 - KRITIČNO** 🚨

#### 1.1 **PDFtoIndex.py - Dependency Hell**
```python
# ❌ PROBLEM
import pytesseract  # Zavisi od Tesseract programa koji nije instaliran
```

**Rješenje:**
- Ukloniti OCR dio ako nije neophodan
- Ili instalirati Tesseract-OCR na sistem

#### 1.2 **main.py - Storage nije spreman**
```python
# ❌ PROBLEM
if os.path.exists("./storage"):
    # Ali markdown fajlovi NISU konvertovani
```

**Rješenje:**
```python
# ✅ FIX
def convert_pdfs_to_markdown(pdf_dir: str, md_dir: str):
    # Raskomentarisati ove linije:
    #split_pdfs(PDF_DIR, SPLIT_DIR, batch_size=10)
    #convert_pdfs_to_markdown(SPLIT_DIR, MD_DIR)
    
    # Trebalo:
    split_pdfs(PDF_DIR, SPLIT_DIR, batch_size=10)
    convert_pdfs_to_markdown(SPLIT_DIR, MD_DIR)
```

#### 1.3 **CompletePageEmbeding.py - Dupliranje koda**
**Rješenje:** Obrisati, koristiti samo main.py sa parametrima

---

### **PRIORITET 2 - VAŽNO** 📍

#### 2.1 **Chunk Size Optimizacija**
**Problem:** Score pada sa povećanjem chunk-a

**Analiza iz grafika:**
```
Chunk 128: 0.677 ✓
Chunk 256: 0.670 ✓
Chunk 512: 0.659 ✓
Chunk 1024: 0.650
Chunk 2048: 0.639 ✗ (najgori!)
```

**Rješenje:**
```python
# Preporuka: 256-512
OPTIMAL_CHUNK_SIZE = 512
OPTIMAL_OVERLAP = 50  # ~20% overlap
```

#### 2.2 **Model Selection - bge-small je pobjednik**
**Podatak:** bge-small ima najbolji score (0.74) i 40% failure rate

**Trenutna upotreba:**
```python
# MjerenjaTestova.py testira sva tri:
EMBED_MODEL_NAME = "BAAI/bge-small-en-v1.5"  # ✓ Koristi se u jednom testu
```

**Preporuka za produkciju:**
```python
Settings.embed_model = HuggingFaceEmbedding(
    model_name="BAAI/bge-small-en-v1.5"  # Umjesto all-MiniLM ili bge-base
)
```

#### 2.3 **Timeout i Performance**
```python
# ❌ PROBLEM
llm_mistral = Ollama(model="gemma4:e2b", request_timeout=300.0)
# 5 minuta timeout je preskupo!
```

**Rješenje:**
```python
# ✅ FIX
llm_mistral = Ollama(model="gemma4:e2b", request_timeout=60.0)
# Ili čak 30 sekundi za brže iteracije
```

#### 2.4 **Similarity Top-K**
```python
# Trenutno
query_engine_mistral = index.as_query_engine(
    llm=llm_mistral, 
    similarity_top_k=2  # ← Premalo!
)
```

**Analiza:** Sa samo 2 chunka, fail rate je visok (30-50%)

**Rješenje:**
```python
similarity_top_k=5  # Koristiti više konteksta
# Ili dinamički:
# - Za kratka pitanja: 3
# - Za dugačka pitanja: 5-7
```

---

### **PRIORITET 3 - POBOLJŠANJA** 💡

#### 3.1 **Logging i Monitoring**
```python
# ❌ Nedostaje
import logging

# ✅ Trebalo
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def ask_gemma(context, question):
    logger.info(f"Query: {question}")
    logger.info(f"Context length: {len(context)}")
    response = ollama.chat(...)
    logger.info(f"Response time: {time_taken}")
    return response
```

#### 3.2 **Error Handling**
```python
# ❌ Trenutno
response = query_engine_mistral.query(prompt)

# ✅ Trebalo
try:
    response = query_engine_mistral.query(prompt)
except TimeoutError:
    logger.error("Query timeout")
    response = "System timeout"
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    response = f"Error: {e}"
```

#### 3.3 **Batch Processing za PDFtoIndex.py**
```python
# ❌ Memorijska bomba
for page in doc:
    # Učitava sve u memoriju

# ✅ Trebalo
from tqdm import tqdm
BATCH_SIZE = 10
for i in tqdm(range(0, len(doc), BATCH_SIZE)):
    batch = doc[i:i+BATCH_SIZE]
    # ...
    gc.collect()  # Oslobodi memoriju
```

#### 3.4 **Caching za Embeddings**
```python
# ❌ Ponovno računa embeddings
embeddings = model.encode(texts)

# ✅ Trebalo
import json
cache_file = "embeddings_cache.json"
if os.path.exists(cache_file):
    embeddings = load_embeddings(cache_file)
else:
    embeddings = model.encode(texts)
    save_embeddings(embeddings, cache_file)
```

#### 3.5 **Dinamički Similarity Top-K**
```python
# ✅ NOVA FUNKCIJA
def get_optimal_top_k(question: str) -> int:
    question_length = len(question.split())
    if question_length < 10:
        return 3
    elif question_length < 20:
        return 5
    else:
        return 7
```

#### 3.6 **Query Rewriting za Bolje Rezultate**
```python
# ✅ NOVA FUNKCIJA
def rewrite_query(question: str, llm) -> str:
    """Repiše pitanje u keyword format za bolje pronalaženje"""
    rewrite_prompt = f"""
    Convert this question into 3-5 keywords for document search:
    Q: {question}
    Keywords:
    """
    response = llm.complete(rewrite_prompt)
    return response.text
```

---

## 📋 REDOSLIJED ISPRAVKI

### **ČEKBEK ZA IMPLEMENTACIJU**

- [ ] **1.1** Riješiti PDFtoIndex.py zavisnosti (Tesseract)
- [ ] **1.2** Raskomentarisati PDF → MD konverziju u main.py
- [ ] **1.3** Obrisati CompletePageEmbeding.py (dupliranje)
- [ ] **2.1** Postaviti OPTIMAL_CHUNK_SIZE = 512, overlap = 50
- [ ] **2.2** Koristiti bge-small kao default embedding model
- [ ] **2.3** Smanjiti timeout na 30-60 sekundi
- [ ] **2.4** Povećati similarity_top_k sa 2 na 5
- [ ] **3.1** Dodati logging u sve funkcije
- [ ] **3.2** Dodati proper exception handling
- [ ] **3.3** Implementirati batch processing u PDFtoIndex.py
- [ ] **3.4** Dodati caching za embeddings
- [ ] **3.5** Implementirati dinamički top_k
- [ ] **3.6** Dodati query rewriting

---

## 📊 GRAFICI - INTERPRETACIJA

### **accuracy_chunk_question_base.png**
- LD3 (Q1): 40% sa chunk 256, pada na 50% sa većim chunk-ovima
- LD2 (Q2): 30-50% - **konzistentno niska**
- LD3 (Q3): 0% - **Model ne pronalazi informaciju**

**Zaključak:** Base model ima problema sa pronalaženjem specifičnih pinova.

### **chunk_vs_score.png**
Jasno pokazuje: **MANJI CHUNK = VIŠI SCORE**
```
128px: 0.677 (best)
2048px: 0.639 (worst)
Razlika: ~6% loss sa većim chunk-ovima
```

### **failure_rate_po_modelu.png**
```
bge-m3:   32% (bez odgovora)
small:    40%
base:     50% (PROBLEM!)
```

**Zaključak:** Base model je upola neuspješniji od m3!

---

## 🎓 ZAKLJUČCI

### ✅ **ŠTA JE DOBRO**
1. Sveobuhvatan test framework sa 125 konfiguracija
2. Tri embedding modela testirana paralelno
3. Dobra analiza sa 13+ grafika
4. Mjerenja vremena su precizna
5. Reproducibilna setup (5 pokretanja po konfiguraciji)

### ❌ **ŠTA JE LOŠE**
1. **PDFtoIndex.py** - Tesseract zavisnost
2. **main.py** - Nije spreman za upotrebu (storage je prazan)
3. **CompletePageEmbeding.py** - Nepotrebno dupliranje
4. **Performance** - timeout i top_k nisu optimizovani
5. **Monitoring** - Nema logging-a ili error handling-a

### 💬 **PREPORUKE**
1. Koristiti **bge-small** umjesto ostalih modela
2. Postaviti **chunk_size = 512**, **overlap = 50**
3. Povećati **top_k sa 2 na 5**
4. Smanjiti **timeout na 30-60 sekundi**
5. Dodati **logging** i **error handling**
6. Riješiti zavisnosti i optimizovati memoriju

---

## 📞 KONTAKT ZONA ZA KOD

| Fajl | Linija | Problem | Prioritet |
|------|--------|---------|-----------|
| PDFtoIndex.py | 6 | `import pytesseract` | 🚨 |
| main.py | 44-45 | Okomentarisane konverzije | 🚨 |
| MjerenjaTestova.py | 103 | timeout=300 je preskup | 📍 |
| main.py | 66 | similarity_top_k=2 je mali | 📍 |
| main.py | 59 | Nema error handling-a | 💡 |
| kompletan projekt | - | Nema logging-a | 💡 |
