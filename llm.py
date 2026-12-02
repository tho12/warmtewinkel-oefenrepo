"""Standaard vaste simulatie; optioneel OpenAI-compatible Chat Completions via .env.

Alleen LLM_MODE=live verstuurt context. Geen automatische fallback tussen modi/endpoints.
"""
from __future__ import annotations
import json
import os
import math
import re
import urllib.request
import urllib.error
from urllib.parse import urlsplit
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
ROOT = Path(__file__).parent
FIXTURES_DIR = ROOT / "fixtures"


def _load_env(path: Path) -> None:
    """Lees .env als die bestaat. Gebruikt python-dotenv als dat er is, anders een eenvoudige parser."""
    try:
        from dotenv import load_dotenv
    except ImportError:
        if not path.exists():
            return
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))
        return
    load_dotenv(path, override=False)


_load_env(ROOT / ".env")
@dataclass
class Reply:
    """Wat het model teruggaf, in een vorm die niet van de provider afhangt."""

    content: str | None
    tool_calls: list[dict[str, Any]] = field(default_factory=list)  # [{"id", "name", "arguments"(dict)}]
    usage: dict[str, int] = field(default_factory=dict)
    model: str = ""
    provider: str = ""

    def as_message(self) -> dict[str, Any]:
        """Het assistant-bericht dat je terug in de conversatie zet."""
        msg: dict[str, Any] = {"role": "assistant", "content": self.content or ""}
        if self.tool_calls:
            msg["tool_calls"] = [
                {"id": tc["id"], "type": "function",
                 "function": {"name": tc["name"], "arguments": json.dumps(tc["arguments"])}}
                for tc in self.tool_calls
            ]
        return msg


class LLMError(RuntimeError):
    pass


_fixture_counters: dict[str, int] = {}


def _fixture_path(tag: str, index: int) -> Path:
    return FIXTURES_DIR / tag / f"{index:03d}.json"


def _replay(tag: str | None) -> Reply:
    if not tag:
        raise LLMError("De simulatie heeft een 'tag' nodig om het juiste opgeslagen antwoord te vinden.")
    i = _fixture_counters.get(tag, 0)
    _fixture_counters[tag] = i + 1
    path = _fixture_path(tag, i)
    if not path.exists():
        raise LLMError(f"Geen opgeslagen antwoord voor '{tag}' stap {i} ({path}). "
                       "De simulatie werkt alleen voor opgenomen oefeningen.")
    data = json.loads(path.read_text(encoding="utf-8"))
    return Reply(content=data.get("content"), tool_calls=data.get("tool_calls", []),
                 usage=data.get("usage", {}), model="vast oefenscenario", provider="simulation")



def reset_fixture_counter(tag: str) -> None:
    _fixture_counters.pop(tag, None)


def scenario_for(question: str) -> str:
    if mode() == "live":
        return "live"  # Geen fixturelookup: vrije vragen werken met hetzelfde agent-contract.
    scenarios = json.loads((FIXTURES_DIR / "scenarios.json").read_text())
    if question not in scenarios:
        raise LLMError("Deze simulatie begrijpt geen vrije vragen. Kies een exacte vraag uit fixtures/scenarios.json; gebruik Copilot voor live onderzoek.")
    return scenarios[question]


def mode() -> str:
    value = os.getenv("LLM_MODE", "simulation").strip().lower()
    if value not in {"simulation", "live"}:
        raise LLMError("LLM_MODE moet simulation of live zijn.")
    return value


def mode_label() -> str:
    if mode() == "simulation":
        return "SIMULATIE: vaste antwoorden, echte tools; geen modelkwaliteitsmeting."
    return "LIVE MODEL: context en tooluitvoer gaan naar het ingestelde endpoint; verbruik kan kosten geven."


def _live_config() -> dict:
    profile = os.getenv("LLM_PROFILE", "").strip().upper()
    if profile and not re.fullmatch(r"[A-Z][A-Z0-9_]*", profile):
        raise LLMError("LLM_PROFILE: gebruik letters, cijfers en underscores, beginnend met een letter.")
    prefix = f"LLM_{profile}_" if profile else "LLM_"
    # Geen vermenging: een profiel gebruikt uitsluitend de eigen URL, key en model.
    get = lambda key, default="": os.getenv(prefix + key, default).strip()
    url, model = get("BASE_URL"), get("MODEL")
    try:
        parsed = urlsplit(url)
        _ = parsed.port
    except ValueError:
        raise LLMError("BASE_URL bevat een ongeldige host of poort.") from None
    if (not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment
            or parsed.scheme not in {"http", "https"}):
        raise LLMError("Stel een geldige BASE_URL in zonder credentials, query of fragment.")
    if parsed.scheme == "http" and parsed.hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise LLMError("Gebruik HTTPS; HTTP is alleen toegestaan voor een lokaal endpoint.")
    if not model:
        raise LLMError("Stel MODEL in voor het gekozen endpointprofiel.")
    try:
        timeout = float(get("TIMEOUT", "60"))
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError
    except ValueError:
        raise LLMError("TIMEOUT moet een positief aantal seconden zijn.") from None
    return dict(url=url.rstrip("/") + "/chat/completions", model=model,
                key=get("API_KEY"), timeout=timeout, temperature=get("TEMPERATURE"))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Verstuur keys en context nooit via een onverwachte redirect.


def _request(config: dict, payload: dict) -> dict:
    headers = {"Content-Type": "application/json"}
    if config["key"]:
        headers["Authorization"] = "Bearer " + config["key"]
    request = urllib.request.Request(config["url"], data=json.dumps(payload).encode(), headers=headers)
    try:
        with urllib.request.build_opener(_NoRedirect()).open(request, timeout=config["timeout"]) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        raise LLMError(f"Live endpoint gaf HTTP {error.code}. Controleer toegang, model en ondersteunde parameters; geen fallback.") from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise LLMError("Live endpoint niet bereikbaar of timeout; geen fallback.") from None
    except (ValueError, UnicodeError):
        raise LLMError("Live endpoint gaf geen geldige JSON-response.") from None


def chat(messages: list[dict[str, Any]], *, tools=None, json_mode=False,
         size="small", model=None, temperature=None, tag: str | None = None,
         show_request: bool = False) -> Reply:
    """Zelfde contract voor simulatie en live. size is alleen achterwaartse compatibiliteit.

    Live: gebruikt het expliciete model of het model van het geselecteerde profiel.
    Temperature wordt alleen meegestuurd wanneer expliciet ingesteld; niet elk model ondersteunt dit.
    """
    if mode() == "simulation":
        if not tag:
            raise LLMError("Kies een vast simulatiescenario met scenario_for(question).")
        return _replay(tag)
    config = _live_config()
    payload = {"model": model or config["model"], "messages": messages, "stream": False}
    if tools:
        payload["tools"] = tools
    if json_mode:
        payload["response_format"] = {"type": "json_object"}
    temp = temperature if temperature is not None else config["temperature"]
    if temp != "":
        try:
            temp = float(temp)
            if not math.isfinite(temp) or not 0 <= temp <= 2:
                raise ValueError
        except (ValueError, TypeError):
            raise LLMError("Temperature moet tussen 0 en 2 liggen.") from None
        payload["temperature"] = temp
    if show_request:
        print("Request JSON zonder credentials:")
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    data = _request(config, payload)
    try:
        choice = data["choices"][0]
        if choice.get("finish_reason") not in {"stop", "tool_calls"}:
            raise ValueError("onvolledig antwoord")
        message = choice["message"]
        content = message.get("content")
        if content is not None and not isinstance(content, str):
            raise ValueError
        calls = []
        for call in message.get("tool_calls") or []:
            args = json.loads(call["function"]["arguments"])
            if (call.get("type") != "function" or not isinstance(args, dict)
                    or not isinstance(call["id"], str) or not isinstance(call["function"]["name"], str)):
                raise ValueError
            calls.append(dict(id=call["id"], name=call["function"]["name"], arguments=args))
        if not calls and not content:
            raise ValueError
        usage = data.get("usage") or {}
        if not isinstance(usage, dict):
            raise ValueError
        return Reply(content=content, tool_calls=calls, usage=usage,
                     model=data.get("model", payload["model"]), provider="openai-compatible")
    except (KeyError, IndexError, TypeError, ValueError, AttributeError):
        raise LLMError("Ongeldig of onvolledig Chat Completions-antwoord; geen tools uitgevoerd, geen fallback.") from None


if __name__ == "__main__":
    import argparse
    from dataclasses import asdict
    parser = argparse.ArgumentParser(description="Simulatiescenario’s of één expliciete live API-demo.")
    parser.add_argument("--prompt", help="Synthetische demo-invoer (alleen met LLM_MODE=live)")
    parser.add_argument("--json", action="store_true", help="Vraag JSON-object output; vereist endpointondersteuning")
    parser.add_argument("--temperature", type=float, help="Alleen gebruiken als het model dit ondersteunt")
    args = parser.parse_args()
    try:
        print(mode_label())
        if mode() == "simulation":
            if args.prompt:
                raise LLMError("Een vrije API-demo vereist LLM_MODE=live; er is niets verstuurd.")
            for question in json.loads((FIXTURES_DIR / "scenarios.json").read_text()):
                print("-", question)
        elif not args.prompt:
            print("Geen call gedaan. Gebruik --prompt voor één live verzoek.")
        else:
            messages = [{"role": "user", "content": args.prompt}]
            reply = chat(messages, json_mode=args.json, temperature=args.temperature, show_request=True)
            print("Response (genormaliseerd, inclusief model en usage):")
            print(json.dumps(asdict(reply), ensure_ascii=False, indent=2))
    except LLMError as error:
        parser.exit(1, str(error) + "\n")
