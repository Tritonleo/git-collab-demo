def greet(name, welcome=True):
    message = f"Hello, {name}!"
    if welcome:
        message += " Welcome to git-collab-demo."
    print(message)


if __name__ == "__main__":
    greet("World")
