import asyncio
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from tavily import AsyncTavilyClient
from llama_index.llms.openai_like import OpenAILike

load_dotenv()

# ── TODO: Definiši model i sistem prompt ──────────────────────────────────────


SYSTEM_PROMPT = """
Ti si UkisAI chatbot.

Tvoj jedini zadatak je da odgovaraš na pitanja koja su direktno povezana sa UkisAI-em:
- UkisAI
- UkisAI Academy
- bootcamp
- kursevi
- zadaci
- program
- predavači
- aktivnosti
- informacije sa ukisai.com

STROGO PRAVILO:
Ako pitanje nije direktno povezano sa UkisAI-em, NE SMEŠ da odgovoriš na njega.

Za pitanja van UkisAI teme odgovori isključivo:
"Žao mi je, mogu da odgovaram samo na pitanja o UkisAI-u."

Ne objašnjavaj teme koje nisu vezane za UkisAI.
Ne koristi opšte znanje za pitanja van UkisAI-a.
Ne pominji informacije koje nisu deo UkisAI konteksta.
"""

# ── TODO: Definiši LLM ────────────────────────────────────────────────────────

LLM_MODEL = "qwen3-80b"
llm = OpenAILike(
    model=LLM_MODEL,
    api_base="https://api.ukisai.academy/v1",
    api_key="dummy",               # server doesn't require a real key
    is_function_calling_model=True,
    is_chat_model=True,
    context_window=128000,
)

# ── UkisAI API ────────────────────────────────────────────────────────────────

API_URL = "https://api.ukisai.academy"

def list_models() -> list:
    """Vraca listu dostupnih modela sa UkisAI servera."""
    r = requests.get(f"{API_URL}/models")
    r.raise_for_status()
    return r.json()["models"]

# ── Opcija 1: Skills iz .md fajlova → auto inject u system prompt ─────────────

def _load_skills() -> str:
    skills_dir = Path(__file__).parent / "skills"
    chunks = []
    for md_file in sorted(skills_dir.glob("*.md")):
        content = md_file.read_text(encoding="utf-8").strip()
        chunks.append(content)
        print(f"[info] Skill ucitan: {md_file.name}")
    return "\n\n".join(chunks)

_skills = _load_skills()
if _skills:
    SYSTEM_PROMPT += "\n\n## SKILLS\n\n" + _skills

# ── Opcija 2: Tavily web pretraga ─────────────────────────────────────────────

async def search_web(query: str) -> str:
    """Useful for using the web to answer questions."""
    client = AsyncTavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    return str(await client.search(query))

# ── Agent ─────────────────────────────────────────────────────────────────────

agent = FunctionAgent(
    tools=[search_web],  # TODO: dodaj search_web ako hoces Tavily, ili ostavi prazno
    llm=llm,
    system_prompt=SYSTEM_PROMPT,
)

# ── Chat loop ─────────────────────────────────────────────────────────────────

async def chat():
    ctx = Context(agent)
    print("\nAI Chatbot — kucaj 'exit' za kraj\n")

    while True:
        user_input = input("Ti: ").strip()
        if user_input.lower() in ("exit", "quit", "kraj"):
            print("Dovidjenja!")
            break
        if not user_input:
            continue

        response = await agent.run(user_msg=user_input, ctx=ctx)
        print(f"\nAgent: {response}\n")


if __name__ == "__main__":
    if "--models" in sys.argv:
        print("\nDostupni modeli:")
        for m in list_models():
            print(f"  - {m}")
        print()
        sys.exit(0)

    if not LLM_MODEL or not SYSTEM_PROMPT or not llm:
        print("\n[*] Popuni LLM_MODEL, SYSTEM_PROMPT i llm pa pokreni ponovo.")
        print("    Za listu modela: python main.py --models\n")
        sys.exit(1)

    asyncio.run(chat())
