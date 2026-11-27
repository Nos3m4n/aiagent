from functions.write_file import write_file


def run_case(file_path: str, content: str) -> None:
    print(f"Result for '{file_path}':")
    print(write_file("calculator", file_path, content))
    print()


if __name__ == "__main__":
    run_case("lorem.txt", "wait, this isn't lorem ipsum")
    run_case("pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    run_case("/tmp/temp.txt", "this should not be allowed")
