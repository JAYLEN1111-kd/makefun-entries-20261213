import os

LINE = (
    "The 400-line config was for scalability; hello world now has "
    "retries, dashboards, and a YAML file that greets me by name "
    "every morning."
)

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
