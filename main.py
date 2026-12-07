"""One-line excuse for breaking production.

Writes the excuse to /output/entry.txt, as the competition kit requires.
The line blames a cache clear, names the database as the casualty, and
stays deadpan about the stampede that followed.
"""

from pathlib import Path

EXCUSE = (
    "I cleared the cache to fix stale prices, so the database "
    "met all 40,000 users personally. Simultaneously."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 180, "excuse must be 1-180 characters"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
