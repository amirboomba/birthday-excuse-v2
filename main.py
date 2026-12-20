from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("I didn't forget your birthday; I respected its privacy and let it celebrate alone, like an introvert.", encoding="utf-8")
