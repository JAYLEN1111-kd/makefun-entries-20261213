import os

LINE = (
    "I added 400 lines of config so 'hello world' would be scalable, "
    "observable, and legally distinct from every tutorial; the YAML "
    "now greets me back."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
