import os
from pathlib import Path

BLEND = """Lavender Light — an original inspired-by blend (10 g roll-on)
Weigh into a glass bottle: jojoba oil 6.8 g; lavender oil 0.8 g; mandarin oil 0.4 g; blackcurrant fragrance oil 0.2 g; petitgrain oil 0.2 g; orange blossom absolute 0.3 g; jasmine absolute 0.3 g; vanilla absolute 0.4 g; cedarwood oil 0.3 g; musk fragrance oil 0.2 g; ambroxan solution 0.1 g.
Label and date the bottle, roll it between your palms until everything melts together, then rest it in a dark cupboard for 14 days, rolling once daily. Lavender leads, citrus sparkles on top, and vanilla and woods warm the finish.
Patch-test one drop on your inner elbow for 24 hours before wearing it; stop if skin itches or reddens. This is my own kitchen blend inspired by published notes, not the proprietary formula."""


def main() -> None:
    assert len(BLEND) <= 800, len(BLEND)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(BLEND + "\n", encoding="utf-8")
    print(BLEND)


if __name__ == "__main__":
    main()
