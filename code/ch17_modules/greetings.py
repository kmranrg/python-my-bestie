"""Small functions for greeting people."""


def hello(name):
    return f"Hello, {name}!"


def goodbye(name):
    return f"Goodbye, {name}. See you soon!"


if __name__ == "__main__":
    print(hello("tester"))
    print(goodbye("tester"))
