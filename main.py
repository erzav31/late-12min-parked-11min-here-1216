import os

ENTRY = "Sorry I'm 12 minutes late: I left on time, but I spent 11 of those minutes sitting in my parked car outside, and technically I was already here."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
