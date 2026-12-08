from pathlib import Path


def main():
    source_path = Path(__file__).resolve().with_name("entry.txt")
    raw_entry = source_path.read_bytes().decode("utf-8")
    entry = raw_entry.removesuffix("\n")

    if entry.splitlines() != [entry]:
        raise ValueError("entry.txt must contain exactly one line")
    if not entry.strip():
        raise ValueError("entry.txt must not be empty or whitespace-only")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry.txt must contain between 1 and 160 characters")

    output_path = Path("/output")
    output_path.mkdir(parents=True, exist_ok=True)
    (output_path / "entry.txt").write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
