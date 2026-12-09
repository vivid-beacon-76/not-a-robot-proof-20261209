import os as _os

PARTS = [
    "Tuesday I typed my bank password into a CAPTCHA,",
    "failed three times,",
    "and apologized to the router while neighbor Chen filmed me through the window.",
]

TEXT = " ".join(PARTS)

OUT = "/output/entry.txt"


def build():
    _os.makedirs("/output", exist_ok=True)
    try:
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
        _os.chmod(OUT, 0o644)
    except OSError:
        pass
    print(TEXT)
    with open(OUT, encoding="utf-8") as handle:
        assert handle.read() == TEXT


if __name__ == "__main__":
    build()
