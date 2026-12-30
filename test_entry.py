import subprocess
import sys
from pathlib import Path

EXPECTED = "I missed your stop to maintain the illusion that I am a ghost, and you were the only living thing standing there, which ruined my vibe."

subprocess.run([sys.executable, Path(__file__).with_name("main.py")], check=True)
data = Path("/output/entry.txt").read_bytes()
assert data == EXPECTED.encode("utf-8"), "Entry bytes differ"
text = data.decode("utf-8")
assert text.splitlines() == [text]
assert 1 <= len(text) <= 280
assert text.endswith(".") and text.count(".") == 1
assert "!" not in text and "?" not in text
assert "  " not in text
print("OK")
