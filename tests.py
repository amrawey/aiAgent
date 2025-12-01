from functions.run_python import run_python_file

def test():
    print("test() is running")
    result = run_python_file("calculator", "main.py")
    #print("Result for current directory:")
    print(result)
    print("")  # blank line

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    #print("Result for 'pkg' directory:")
    print(result)
    print("**")

    result = run_python_file("calculator", "tests.py")
    #print("Result for '/bin' directory:")
    print(result)
    print("**")

    result = run_python_file("calculator", "../main.py")
    #print("Result for '/bin' directory:")
    print(result)
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    #print("Result for '/bin' directory:")
    print(result)
    print("")

    result = run_python_file("calculator", "lorem.txt")
    #print("Result for '/bin' directory:")
    print(result)
    print("")

if __name__ == "__main__":
    test()