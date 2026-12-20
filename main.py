import os

LINE = (
    "I drop at the plot twist because you buried me behind the fish tank, "
    "and the microwave, my only friend at 2.4 GHz, keeps screaming over your movie."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
