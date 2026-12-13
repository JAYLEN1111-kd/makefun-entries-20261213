import os

LINE = (
    "Being human: forced updates, no refund window, bugs shipped "
    "daily, and the battery dies just before the good part. ★★☆☆☆"
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
