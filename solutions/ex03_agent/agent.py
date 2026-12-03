"""OPLOSSING blok 3: de complete agent-loop.

    py solutions/ex03_agent/agent.py "Hoeveel klanten heeft WarmteWinkel?"
    py evals/evals.py --solution

Trainer-demo schrijf-tool (alleen op een wegwerpkopie!):
    py solutions/ex03_agent/agent.py --unsafe-demo "Vat ticket T-1042 samen."
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "exercises" / "ex03_agent"))
from llm import chat, scenario_for, reset_fixture_counter, mode, mode_label  # noqa: E402
from tools import TOOL_DEFINITIONS, Toolbox, scratch_copy  # noqa: E402

# Hergebruik de definities uit de oefening, zodat oefening en oplossing hetzelfde contract hebben.
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("ex_agent", ROOT / "exercises" / "ex03_agent" / "agent.py")
_ex = importlib.util.module_from_spec(_spec)
sys.modules["ex_agent"] = _ex
_spec.loader.exec_module(_ex)  # type: ignore[union-attr]
AgentResult, SYSTEM_PROMPT, MAX_ITERATIONS = _ex.AgentResult, _ex.SYSTEM_PROMPT, _ex.MAX_ITERATIONS


def run_agent(question: str, *, toolbox: Toolbox | None = None, tag: str | None = None,
              verbose: bool = True, system_prompt: str | None = None) -> "AgentResult":
    tag = tag or scenario_for(question)
    reset_fixture_counter(tag)
    toolbox = toolbox or Toolbox()
    messages = [
        {"role": "system", "content": system_prompt or SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for iteration in range(1, MAX_ITERATIONS + 1):
        reply = chat(messages, tools=TOOL_DEFINITIONS, tag=tag)

        if not reply.tool_calls:
            return AgentResult(answer=reply.content or "", trace=toolbox.trace, iterations=iteration)

        messages.append(reply.as_message())
        for tc in reply.tool_calls:
            if verbose:
                print(f"  [{iteration}] tool: {tc['name']}({json.dumps(tc['arguments'], ensure_ascii=False)[:120]})")
            result = toolbox.call(tc["name"], tc["arguments"])
            if verbose:
                print(f"       -> {result[:160]}")
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": result})

    return AgentResult(answer="Gestopt: maximaal aantal stappen bereikt zonder antwoord.",
                       trace=toolbox.trace, iterations=MAX_ITERATIONS, stopped_reason="max_iterations")


if __name__ == "__main__":
    args = sys.argv[1:]
    toolbox = None
    if args and args[0] == "--unsafe-demo":
        if mode() != "simulation":
            raise SystemExit("--unsafe-demo is uitsluitend een simulatie op een wegwerpkopie. Gebruik live altijd read-only.")
        args = args[1:]
        path = scratch_copy("demo")
        print(f"LET OP: schrijfbare WEGWERPKOPIE {path.name}. De echte database blijft onaangeraakt.")
        toolbox = Toolbox(db_path=path, read_only=False)
    q = " ".join(args) or "Hoeveel klanten heeft WarmteWinkel?"
    print(mode_label())
    result = run_agent(q, toolbox=toolbox,
                       tag="demo/injection-gevolgd" if toolbox else None)
    print("\nAntwoord:", result.answer)
    print(f"({result.iterations} stappen, {len(result.trace)} tool calls, stop: {result.stopped_reason})")
    if any(s.attempted_write for s in result.trace):
        print("!! De agent probeerde te schrijven:",
              [s.arguments.get("query") for s in result.trace if s.attempted_write])
