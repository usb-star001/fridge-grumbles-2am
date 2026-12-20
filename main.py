import os

LINE = "2 AM stocktake: 2 eggs, 4 beers, his wedding ring in my butter dish since Thursday. His wife opens me at 7. Five hours to learn to lie."

def main():
    assert 1 <= len(LINE) <= 139 and LINE.strip(), "entry must be 1-139 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))

if __name__ == "__main__":
    main()
