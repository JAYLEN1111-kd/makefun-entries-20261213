import os

LINE = (
    "★★☆☆☆: Generous with tips, ruthless at 2:47 a.m. — bought a "
    "sleep app, stayed up reviewing it, and still pays for three "
    "subscriptions he has never opened."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
