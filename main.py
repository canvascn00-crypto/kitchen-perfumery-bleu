#!/usr/bin/env python3
"""kitchen-perfumery-bleu — entry program. Writes the entry text to /output/entry.txt deterministically."""
import os
TEXT = "Fresh-woody kitchen perfume (10.0g concentrate)\nTop: lemon 1.4g, mint 0.4g.\nHeart: grapefruit 1.6g, ginger 0.6g.\nBase: cedarwood 2.8g, sandalwood 2.2g, incense 1.0g.\n1. Weigh base oils into a clean glass bottle; swirl 1 minute.\n2. Add grapefruit and ginger, then lemon and mint last; swirl again.\n3. Add 45g perfumer's alcohol (or 45g jojoba oil for a roll-on); shake 30 seconds.\n4. Cap, store dark and cool 14 days, shaking gently daily; rest 48 hours before use.\nSafety: patch-test one diluted dab on your inner elbow, wait 24 hours, and stop if it itches or reddens."
def main() -> None:
    assert 1 <= len(TEXT) <= 800 and TEXT.strip() == TEXT
    assert abs(1.4+0.4+1.6+0.6+2.8+2.2+1.0-10.0) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
if __name__ == "__main__":
    main()
