import os

# Agent status update, five-minute task on day three, cap 160 chars.
line = (
    "Status: the five-minute task is on day three, but good news, "
    "I have automated the part where I say 'almost done.'"
)


def check(text):
    assert text == text.strip() and "\n" not in text
    assert 1 <= len(text) <= 160, len(text)
    assert "five-minute" in text and "day three" in text
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
