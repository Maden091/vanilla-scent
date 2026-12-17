import os
from pathlib import Path

RECIPE = """Salted Muscovado & Cracked Bean Hearth Simmer (12-18 m2 room)

Ingredients:
- 18 g whole coffee beans, cracked
- 3 g vanilla bean (1 pod), split
- 12 g dark muscovado sugar
- 8 g fresh orange peel (no pith)
- 1 g cardamom pods (2), crushed
- 0.5 g sea salt (anti-bitter pinch)
- 450 g water

Steps:
1. Dry-toast coffee and cardamom in a dry pan over medium-low heat 90 sec until fragrant, never smoking.
2. Off heat, stir in water, muscovado, orange peel, and salt.
3. Simmer uncovered at 80-85 C (bare simmer, no boil) for 15 min.
4. Remove from heat and add split vanilla bean so heat does not scorch its aromatics.
5. Day-2 refresh: add 150 g water and re-warm gently 10 min.

Aroma: Roasted cafe, caramelized molasses, bright citrus, creamy vanilla.
Safety: Room scent only; never leave unattended and do not apply to body."""


def validate_recipe(text: str) -> None:
    """Ensure recipe has gram measurements, no forbidden terms, and fits under 900 chars."""
    if len(text) >= 900:
        raise ValueError(f"Recipe too long: {len(text)} chars (limit < 900)")
    if " g " not in text:
        raise ValueError("Recipe must include gram measurements")
    lowered = text.lower()
    for forbidden in ("alcohol", "vodka", "skin"):
        if forbidden in lowered:
            raise ValueError(f"Forbidden term found: {forbidden}")


def write_output(text: str) -> None:
    """Write entry.txt to MAKEFUN_OUTPUT_DIR or /output if the directory exists."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.is_dir():
        return
    try:
        (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> int:
    validate_recipe(RECIPE)
    print(RECIPE)
    write_output(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
