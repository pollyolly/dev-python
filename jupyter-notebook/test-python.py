def what_to_say_decorator(func):
    print("Before calling the function")
    print(func())
    print("After calling the function")

@what_to_say_decorator
def say():
    return "Who are you?"
