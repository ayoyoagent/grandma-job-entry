import os

LINE = (
    "Grandma, I'm a UX designer: I move buttons around until "
    "people stop calling their grandchildren for help."
)

# Winner-study style (2026-12-20): short, one punchline, plain words.
# The joke lands on "grandchildren" — grandma hears her own phone ringing.


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
