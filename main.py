import os

TIP = (
    "Tip: Snooze skips the morning cutscene, but rent day spawns "
    "early, fully healed, and carrying late fees."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
