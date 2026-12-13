import os

LINE = (
    "3 a.m.: cold lasagna straight from the tray, a whisper about "
    "'evening out the edges,' and tomorrow the cat takes the blame "
    "— the cat was asleep in my crisper."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
