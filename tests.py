from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    working_dir = "calculator"
    # root_content = get_files_info(working_dir)
    # print(root_content)
    # pkg_content = get_files_info(working_dir, "pkg")
    # print(pkg_content)
    # bin_content = get_files_info(working_dir, "/bin")
    # print(bin_content)
    # back_content = get_files_info(working_dir, "../")
    # print(back_content)
    # lorem_content = get_file_content(working_dir, "lorem.txt")
    # print(lorem_content)

    # main_content = get_file_content("calculator", "main.py")
    # print(main_content)

    # calculator_content = get_file_content("calculator", "pkg/calculator.py")
    # print(calculator_content)

    # cat_content = get_file_content("calculator", "/bin/cat")
    # print(cat_content)

    # not_exist = get_file_content("calculator", "pkg/does_not_exist.py")
    # print(not_exist)

    # lorem_content = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    # print(lorem_content)
    # pkg_content = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    # print(pkg_content)
    # temp_content = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    # print(temp_content)
    # print(run_python_file("calculator", "main.py"))
    # print(run_python_file("calculator", "main.py", ["3 + 5"]))
    # print(run_python_file("calculator", "tests.py"))
    # print(run_python_file("calculator", "../main.py"))
    # print(run_python_file("calculator", "nonexistent.py"))
    # print(run_python_file("calculator", "lorem.txt"))

main()