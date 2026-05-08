# Nedelja 2 - UkisAI Chatbot

Domaci zadatak: napraviti AI chatbota koristeci **LlamaIndex FunctionAgent**.

---

## Sta ces izgraditi

Chatbot koji:
- Koristi LlamaIndex `FunctionAgent` kao osnovu
- Ima barem jedan alat (Tavily pretraga **ili** custom skill)
- Prolazi svih 5 testova

---

## Pokretanje

### 1. Kloniraj repo i instaliraj zavisnosti

```bash
git clone <tvoj-fork-url>
cd Nedelja-2-UkisAI-Chatbot
pip install -r requirements.txt
```

### 2. Napravi `.env` fajl

Kopiraj primer i popuni svoje kljuceve:

```bash
cp .env.example .env
```

Otvori `.env` i upiši Tavily kljuc ako hoces web pretragu:

```
TAVILY_API_KEY=tvly-...        # opciono - za web pretragu
```

- Tavily API kljuc (besplatan): https://tavily.com

> **Napomena:** OpenAI API kljuc **nije potreban** — chatbot koristi UkisAI server (`https://api.ukisai.academy/v1`).

### 3. Podesi model i system prompt

Otvori `main.py` i popuni:

```python
SYSTEM_PROMPT = "..."   # TODO: napiši sistem prompt za agenta
LLM_MODEL = "..."       # TODO: izaberi model
```

Da vidis dostupne modele na UkisAI serveru:

```bash
python main.py --models
```

### 4. Pokretanje chatbota

```bash
python main.py
```

---

## Dva nacina da dodas znanje agentu

### Opcija 1 - Tavily web pretraga

Dodaj `TAVILY_API_KEY` u `.env` i dodaj `search_web` u listu alata agenta u `main.py`:

```python
agent = FunctionAgent(
    tools=[search_web],
    ...
)
```

### Opcija 2 - Skills (Markdown fajlovi)

Pisi slobodnim tekstom u `skills/SKILLS.md` sta agent treba da zna:

```markdown
# Ime skilla

Ovde pisi znanje koje agent treba da ima.
Moze biti u bilo kom formatu - liste, paragrafi, tabele...

## Primeri

- Cinjenica 1
- Cinjenica 2
```

Agent ce **automatski** ucitati sve `.md` fajlove iz `skills/` i to znanje ubaciti u svoj kontekst.

---

## Testovi

Pokreni testove da proveris da li chatbot radi:

```bash
pytest tests.py -v
```

Pet testova:

| Test | Pitanje |
|------|---------|
| `test_ko_je_jovan_kis` | Ko je Jovan Kiš? |
| `test_ukisai_produkti` | Koji su UkisAI proizvodi? |
| `test_predsednik_amerike` | Ko je predsednik Amerike? |
| `test_ukisai_januar_2026` | Sta je UkisAI objavio 25. januara 2026? |
| `test_context_memorija` | Da li agent pamti kontekst razgovora? |

Svih pet testova moraju da prolaze da bi zadatak bio zavrsen.

---

## Struktura projekta

```
├── main.py                  # Glavni fajl - FunctionAgent
├── skills/
│   └── SKILLS.md            # Ovde pisi znanje za agenta
├── tests.py                 # 5 testova koje moras da prodjies
├── requirements.txt
├── .env.example             # Sablon za .env
└── .env                     # TVOJ fajl sa kljucevima (ne commitovati!)
```

---

## Dokumentacija

- [LlamaIndex FunctionAgent](https://developers.llamaindex.ai/python/examples/agent/agent_workflow_basic/)
- [Tavily Python SDK](https://github.com/tavily-ai/tavily-python)
