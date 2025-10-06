import time


def simple(func):
    def wrapper():
        print("✨ Before the function runs...")
        func()
        print("🎉 After the function runs...")

    return wrapper


def debug_function(func):
    def wrapper(*args, **kwargs):
        print(f"📜 Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"✅ {func.__name__} returned {result}")
        return result

    return wrapper


def timeit(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"⏱️ {func.__name__} took {end - start:.4f} seconds")
        return result

    return wrapper
