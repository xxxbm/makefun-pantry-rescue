"""Midnight pantry rescue card: 600-950 characters, cap 1000.

The dish is garlic-chilli spaghetti from cupboard staples, because
midnight cooking fails on missing ingredients, not technique. Exact
ratios, one pan plus the pasta pot, and the pro tip is pasta water
as the sauce itself, so nothing extra needs buying.
"""
from pathlib import Path

LINES = [
    "Midnight Pantry Rescue: Garlic-Chilli Spaghetti (1 tired cook)",
    "From the cupboard: 100g spaghetti, 3 tbsp olive oil, 3 garlic",
    "cloves sliced, 1 tsp chilli flakes, 40g breadcrumbs or crushed",
    "crackers, lemon zest or 1 tsp vinegar, salt, black pepper.",
    "1. Boil pasta in well-salted water; save 200ml pasta water.",
    "2. Cold pan: oil + garlic + chilli, warm gently 2 min until",
    "   pale gold, never brown, or the garlic turns bitter.",
    "3. Toast crumbs in the same oil 1 min; set aside for crunch.",
    "4. Drain pasta 1 min early, toss in pan with 100ml pasta water",
    "   over heat 60 seconds until glossy; splash more if dry.",
    "5. Off heat: lemon zest or vinegar, pepper, crumbs on top.",
    "Pro tip: pasta water is the sauce; its starch glues oil to",
    "noodles, so no cream or shop trip is needed at 1 a.m.",
]
CARD = "\n".join(LINES)


def vet_card(text: str) -> str:
    """Inside 600-950 chars with ingredients, method and pro tip."""
    if not 600 <= len(text) <= 950:
        raise ValueError(f"card is {len(text)} chars, want 600-950")
    for token in ("100g", "Pro tip", "pasta water"):
        if token not in text:
            raise ValueError(f"card must state {token}")
    return text


def deliver(text: str) -> Path:
    """Write the card where the judge reads it."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the pantry card")


if __name__ == "__main__":
    card = vet_card(CARD)
    print(deliver(card))
    print(card)
