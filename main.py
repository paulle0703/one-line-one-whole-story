import os

ENTRY = "He kept his father's unopened letters in a drawer for thirty years, then finally read them and learned his father had been writing to a stranger."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
