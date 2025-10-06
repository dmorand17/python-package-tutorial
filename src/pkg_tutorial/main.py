import sys
import time

from pkg_tutorial.decorators import debug_function, simple, timeit


@simple
def say_hi():
    print("Hi there 👋")


@timeit
def slow_function():
    time.sleep(2)
    return "Done!"


@debug_function
def add(a, b):
    return a + b


def main():
    print("Hello from python-packages-tutorial!")
    print()
    say_hi()
    print()
    slow_function()
    print()
    add(5, 3)


if __name__ == "__main__":
    print("Python path:", sys.path)
    main()
