import os

LINE = "3:04am. You left that Tupperware in me since Sunday. It's making sounds now, and I'm not raising it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
