# Kitchen candle recipe, original inspired-by blend.
from pathlib import Path

candle = """Mahogany Teakwood-inspired candle (original blend, 200g jar)
Wax: 170g soy wax. Fragrance 17g total (10% load): mahogany fragrance oil 7g, teakwood oil 5g, dark oak oil 3g, frosted lavender oil 2g. Wick: CD 12 cotton wick, centred with a sticker.
1. Melt wax in a double boiler to 75C, remove from heat.
2. At 65C stir in fragrance oils for 2 minutes.
3. Pour slowly at 57C into the jar, keep wick centred, cool undisturbed 24 hours.
4. Trim wick to 5mm, cure 7 days before first burn.
Safety: burn on a heatproof surface, never leave unattended, stop when 10mm wax remains."""

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(candle, encoding="utf-8")
