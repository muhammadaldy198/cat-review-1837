import os
# A fake mouse deserves a real review.

TEXT = (
    "One star. My human's home office: two screens, one fake mouse, "
    "zero respect. I delivered a real mouse. He screamed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
