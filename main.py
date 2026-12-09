from os import makedirs
from os.path import join

LINE = "I once typed my Wi-Fi password into a CAPTCHA, failed it twice, and shouted at the router while my neighbor Dave watched through the window."

def main():
    makedirs("/output", exist_ok=True)
    target = join("/output", "entry.txt")
    try:
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)

if __name__ == "__main__":
    main()
