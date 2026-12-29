"""Times the real AI photo check. Set ANTHROPIC_API_KEY, put photos in test_photos/, then run this."""
import sys, time, base64, pathlib
ROOT = pathlib.Path(__file__).parents[1]; sys.path.insert(0, str(ROOT/"backend"/"app"))
import main
if not main.KEY: sys.exit("Set ANTHROPIC_API_KEY first.")
rows = []
for f in sorted((ROOT/"test_photos").glob("*.jp*g")):
    url = "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()
    t = time.perf_counter()
    try: out = main.ask("Judge only what is visible: is there a water leak or damage? Never call anything safe. Reply in one short sentence.", url)
    except Exception as e: out = f"ERROR {e!r}"
    rows.append(f"| {f.name} | {time.perf_counter()-t:.1f} s | {' '.join(out.split())} | |")
(ROOT/"docs"/"AI_RESULTS.md").write_text("# AI photo check\n\n| Photo | Time | AI answer | Correct? (fill in) |\n|---|---|---|---|\n" + "\n".join(rows) + "\n\nCost: read the usage page of your API console after this run and divide by the number of photos.\n", encoding="utf-8")
print(len(rows), "photos measured")