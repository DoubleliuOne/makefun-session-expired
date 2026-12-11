import os

LINE = "Your session has expired, taking the twenty minutes of form you hadn't saved with it. Log in again to start from a blank page."

def main():
    try:
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(LINE)
    except OSError:
        print(LINE)

if __name__ == "__main__":
    main()
