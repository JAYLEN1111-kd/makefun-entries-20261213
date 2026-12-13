import os

LINE = (
    "Your 'quick call' at 6:58 p.m. ran till nine; I nodded like a "
    "team player while quietly rewriting my resume inside the deck "
    "you were sharing."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
