"""One-line excuse for being late (120 characters max)."""
import os

TEXT = (
    "Sorry I'm late — my neighbour's toddler hid my shoe in the rice "
    "cooker, and breakfast started smelling like socks."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
