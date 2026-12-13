import os

LINE = (
    "★★★☆☆: Forty-one deaths to one spike pit, a noodle break "
    "mid-boss, and 900 potions saved for a rainy day that never "
    "comes; I only get three lives."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
