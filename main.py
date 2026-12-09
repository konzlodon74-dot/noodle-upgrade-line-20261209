import os

LINE = "Swirl in chili crisp and scallion oil, crown it with a jammy 6-minute egg, and finish with lime so each slurp is silky, fiery, bright and restaurant-grade."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
