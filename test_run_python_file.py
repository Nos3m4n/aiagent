from functions.run_python_file import run_python_file


def run_case(file_path: str, args: list[str] | None = None) -> None:
    label = f"'{file_path}'" if args is None else f"'{file_path}' with args {args}"
    print(f"Result for {label}:")
    print(run_python_file("calculator", file_path, args))
    print()


if __name__ == "__main__":
    run_case("main.py")
    run_case("main.py", ["3 + 5"])
    run_case("tests.py")
    run_case("../main.py")
    run_case("nonexistent.py")
    run_case("lorem.txt")
