"""Small, dependency-free check for the VS Code Git setup."""


def add(left: int, right: int) -> int:
    return left + right


if __name__ == "__main__":
    assert add(2, 3) == 5
    print("VS_CODE_EDITOR_OK")
