import os

LINE = (
    "$98,150 next Friday: one sleepy whale mistakes the one-minute "
    "chart for a heart monitor, panics, and market-buys the dip "
    "that wasn't."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
