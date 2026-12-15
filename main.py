import os
from pathlib import Path

entry = (
    "Sorry I'm late — Dad texted 'call when you're free,' he's never free, "
    "so I called at once and got eleven minutes on the ladder he's decided not to buy."
)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")

print(entry)
print(len(entry))
