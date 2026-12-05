from pathlib import Path


def get_data(day: int) -> bytes:
    path = Path().cwd() / "input.txt"
    if not path.exists():
        raise FileNotFoundError(f"File {path}")
    return path.read_bytes()
