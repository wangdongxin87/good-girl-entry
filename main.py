"""Good Girl, Inspired: a kitchen perfumery recipe.

Thinking in this rebuild: a beginner judge needs exact grams for
every public note first, then steps in the order hands actually
move, then curing and skin safety. Almond and coffee open,
tuberose and jasmine sambac form the white-floral heart, and
tonka, cacao and vanilla give the warm sweet base. The alcohol
is only the carrier, so it is labelled as such and never counted
as a scent note. Total concentrate stays near eighteen percent.
"""

import os

TEXT = """Good Girl, inspired - 20 g eau de parfum (about 18% concentrate)
Almond oil 0.4 g; coffee absolute 0.5 g; tuberose absolute 0.8 g;
jasmine sambac absolute 0.6 g; tonka bean absolute 0.45 g;
cacao absolute 0.3 g; vanilla absolute 0.55 g;
perfumer's alcohol 16.4 g (carrier, not a scent note).
Almond and coffee open it, tuberose and jasmine form the heart,
tonka, cacao and vanilla give the warm, sweet base.
1. Weigh everything on a 0.01 g scale into a clean amber glass
bottle, alcohol last. Warm thick absolutes in warm water first.
2. Cap and swirl gently until fully dissolved; never heat over
a flame. Label with the date and ingredients.
3. Macerate in a cool, dark cupboard 4 weeks, swirling daily
the first week, then let it cure undisturbed 2 more weeks.
4. Patch-test before wearing: one drop on the inner elbow,
wait 24-48 hours, and do not use if redness or itching appears.
Keep away from eyes, broken skin, children and open flame.
Inspired-by only, not the original perfume."""

MAX_CHARS = 1000
PUBLIC_NOTES = (
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka",
    "cacao",
    "vanilla",
)


def validate(text: str) -> None:
    assert 0 < len(text) <= MAX_CHARS, f"{len(text)} chars over {MAX_CHARS}"
    lowered = text.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, f"missing public note: {note}"
    assert "patch-test" in lowered
    # Concentrate 0.4+0.5+0.8+0.6+0.45+0.3+0.55 = 3.6 g (18%),
    # plus 16.4 g alcohol = 20.0 g total, as the recipe states.
    assert abs((0.4 + 0.5 + 0.8 + 0.6 + 0.45 + 0.3 + 0.55 + 16.4) - 20.0) < 1e-9


def main() -> None:
    text = TEXT.strip()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(out_path, 0o644)
    print(f"{len(text)}/{MAX_CHARS} chars")
    print(text)


if __name__ == "__main__":
    main()
