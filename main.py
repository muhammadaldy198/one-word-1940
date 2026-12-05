from pathlib import Path
# A solitary word can hold its ground without needing any company around it.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("indomitable", encoding="utf-8")


if __name__ == "__main__":
    main()
