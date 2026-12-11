import os

# A short letter (700 characters max) to a friend after their first
# crypto mistake. Warmth over cleverness; one honest lesson only.
# Revised: ends on trust, not on the chart, so the friend steadies.
LETTER = (
    "Hey. I know that hollow feeling — I have stared at the same red "
    "number, refreshing it like it might apologise. It won't, and that "
    "is not the same as you being foolish. You paid tuition to a market "
    "that teaches everyone this way. Keep the lesson, not the shame: "
    "never risk money you need, and write down why you buy before you "
    "buy. Rest tonight. We will look at it together tomorrow, slowly, "
    "and you are still the person I trust with the important things."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LETTER + "\n")
    except OSError:
        pass
    print(LETTER)


if __name__ == "__main__":
    main()
