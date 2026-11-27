from functions.get_file_content import get_file_content


def test_truncation() -> None:
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
    print()


def run_case(file_path: str) -> None:
    print(f"Result for '{file_path}':")
    print(get_file_content("calculator", file_path))
    print()


if __name__ == "__main__":
    test_truncation()
    run_case("main.py")
    run_case("pkg/calculator.py")
    run_case("/bin/cat")
    run_case("pkg/does_not_exist.py")
