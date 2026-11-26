from functions.get_files_info import get_files_info


def run_case(directory: str) -> None:
    label = "current" if directory == "." else f"'{directory}'"
    print(f"Result for {label} directory:")

    result = get_files_info("calculator", directory)
    indent = "    " if result.startswith("Error:") else "  "
    for line in result.splitlines():
        print(f"{indent}{line}")
    print()


if __name__ == "__main__":
    run_case(".")
    run_case("pkg")
    run_case("/bin")
    run_case("../")
