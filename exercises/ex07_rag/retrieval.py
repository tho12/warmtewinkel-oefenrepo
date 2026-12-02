"""Zoeken in de FAQ van WarmteWinkel: de 'R' van RAG.

Dit is bewust simpel: BM25, een klassiek zoekalgoritme op woorden (zoals een zoekmachine
van vóór de LLM's). Echte RAG-systemen gebruiken vaak embeddings of een combinatie (hybride
zoeken), zodat 'lawaai' ook 'geluid' vindt. Het principe blijft gelijk:
documenten -> stukken (chunks) -> beste stukken bij een vraag -> in de prompt.

Dit bestand is af. Je hoeft het niet te wijzigen; lees het wel.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

FAQ_DIR = Path(__file__).resolve().parents[2] / "data" / "faq"

STOPWORDS = set(
    "de het een en of in op aan van voor met bij naar dat die dit is zijn wordt worden je jij jouw mijn ik "
    "wij we u er als dan ook niet geen wel te om tot uit over hoe wat wie waar wanneer waarom kan kun "
    "mag moet heb hebt heeft krijg krijgt mijn ons onze".split()
)


@dataclass
class Chunk:
    id: str        # bestand#kop, bruikbaar als bronvermelding
    title: str
    text: str


def load_chunks(faq_dir: Path = FAQ_DIR) -> list[Chunk]:
    """Knip elk markdown-bestand op bij '## '-koppen: één kop = één chunk."""
    chunks = []
    for path in sorted(faq_dir.glob("*.md")):
        parts = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]
        for part in parts:
            title, _, body = part.partition("\n")
            plain = unicodedata.normalize("NFKD", title.lower()).encode("ascii", "ignore").decode()
            slug = re.sub(r"[^a-z0-9]+", "-", plain).strip("-")
            chunks.append(Chunk(f"{path.stem}#{slug}", title.strip(), " ".join(body.split())))
    return chunks


def tokenize(text: str) -> list[str]:
    """Kleine letters, woorden, stopwoorden eruit, en een grove 'stemmer' (radiatoren -> radiator)."""
    words = re.findall(r"[a-zà-ü0-9]+", text.lower())
    out = []
    for w in words:
        if w in STOPWORDS:
            continue
        for suf in ("en", "s", "e"):
            if len(w) > 4 and w.endswith(suf):
                w = w[: -len(suf)]
                break
        out.append(w)
    return out


class BM25:
    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75):
        self.chunks, self.k1, self.b = chunks, k1, b
        self.docs = [tokenize(c.title + " " + c.text) for c in chunks]
        self.avg = sum(map(len, self.docs)) / len(self.docs)
        df = Counter(t for d in self.docs for t in set(d))
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def search(self, query: str, k: int = 3) -> list[tuple[Chunk, float]]:
        q = tokenize(query)
        scored = []
        for chunk, doc in zip(self.chunks, self.docs):
            tf = Counter(doc)
            s = sum(
                self.idf.get(t, 0) * tf[t] * (self.k1 + 1)
                / (tf[t] + self.k1 * (1 - self.b + self.b * len(doc) / self.avg))
                for t in q if t in tf
            )
            scored.append((chunk, round(s, 2)))
        scored.sort(key=lambda x: -x[1])
        return [x for x in scored[:k] if x[1] > 0]


# Retrieval-evals: zit het juiste stuk in de top 3? Dit kun je testen zónder LLM.
RETRIEVAL_EVALS = [
    ("Hoe lang garantie heb ik op mijn warmtepomp?", "garantie#garantie-op-warmtepompen"),
    ("Mijn ketel geeft foutcode E37, wat moet ik doen?", "foutcodes#foutcode-e37-cv-ketel"),
    ("Mag ik zelf mijn radiatoren ontluchten?", "ontluchten#mag-ik-zelf-ontluchten"),
    ("Wat kost het onderhoudscontract per maand?", "onderhoud#onderhoudscontract"),
    ("Kan ik een geïnstalleerde ketel terugsturen?", "retour#geinstalleerde-apparaten"),
    ("Wat is de levertijd van mijn bestelling?", "levering#levertijd"),
    # Bewust moeilijk: andere woorden dan in het document ('lawaai' vs 'geluid', 'tikkend').
    ("Mijn warmtepomp maakt lawaai", "geluid#tikkend-geluid-bij-een-warmtepomp"),
]


def recall_at_k(index: BM25, k: int = 3) -> tuple[float, list[str]]:
    misses = []
    for q, expected in RETRIEVAL_EVALS:
        if expected not in [c.id for c, _ in index.search(q, k)]:
            misses.append(q)
    return 1 - len(misses) / len(RETRIEVAL_EVALS), misses


if __name__ == "__main__":
    idx = BM25(load_chunks())
    score, misses = recall_at_k(idx)
    print(f"{len(idx.chunks)} chunks · recall@3 = {score:.0%}")
    for m in misses:
        print("  gemist:", m)
