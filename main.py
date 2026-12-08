import os

TEXT = "HOOK 0-2s:06:00 alarm,balance+;'I slept,AI farmed—how much?'CAPS:word-by-word,72pt white,$/time yellow,low.RET:3-12 02:00/03:30/05:00 1 line,13-20 failure,21-27 balance+'wait—',28-30 payoff loop,tomorrow Q.TOOLS:Runway 9:16,11Labs,CapCut,gap<0.4s.LOCKS:same 3 locks next Short."


def main():
    assert 1 <= len(TEXT.strip()) <= 280, len(TEXT.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print("chars:", len(TEXT.strip()))


if __name__ == "__main__":
    main()
