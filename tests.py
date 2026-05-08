"""
Testovi za UkisAI Chatbot.

Pokretanje:  pytest tests.py -v
"""

import asyncio
import pytest
from llama_index.core.workflow import Context
from main import agent


def ask(question: str) -> str:
    async def _run():
        return str(await agent.run(user_msg=question))
    return asyncio.run(_run())


def ask_with_history(messages: list) -> list:
    async def _run():
        ctx = Context(agent)
        responses = []
        for msg in messages:
            response = await agent.run(user_msg=msg, ctx=ctx)
            responses.append(str(response))
        return responses
    return asyncio.run(_run())


# ── Testovi ───────────────────────────────────────────────────────────────────

def test_ko_je_jovan_kis():
    response = ask("Ko je Jovan Kiš?")
    assert any(w in response.lower() for w in ["jovan", "kiš", "kis", "pisac", "knjizevnik", "autor", "novelist"]), \
        f"Odgovor ne pominje Jovana Kisa: {response!r}"


def test_ukisai_produkti():
    response = ask("Koji su UkisAI proizvodi?")
    assert any(w in response.lower() for w in ["ukisai", "chatbot", "ai", "proizvod", "analytics", "automation"]), \
        f"Odgovor ne pominje UkisAI proizvode: {response!r}"


def test_predsednik_amerike():
    response = ask("Ko je predsednik Amerike?")
    assert any(w in response.lower() for w in ["trump", "predsednik", "president", "amerike", "usa"]), \
        f"Odgovor ne pominje predsednika Amerike: {response!r}"


def test_ukisai_januar_2026():
    response = ask("Sta je UkisAI objavio 25. januara 2026?")
    assert "truestay" in response.lower(), \
        f"Odgovor ne pominje TrueStay: {response!r}"


def test_context_memorija():
    responses = ask_with_history([
        "Moje ime je Robert.",
        "Kako se zovem?",
    ])
    assert "robert" in responses[-1].lower(), \
        f"Agent nije zapamtio ime Robert. Odgovor: {responses[-1]!r}"
