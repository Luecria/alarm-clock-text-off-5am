"""Write the alarm clock's 5 A.M. text for the make.fun competition."""

from pathlib import Path

# The alarm clock cc's your 2am self on last night's gym plan.
LINE = "Morning! Just circling back on the 5am gym plan 11pm you made — 2am you has been cc'd and already objects."


def validate():
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    assert LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith(".")


def main():
    validate()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
    print(LINE)
    print(f"Characters: {len(LINE)}")


if __name__ == "__main__":
    main()
