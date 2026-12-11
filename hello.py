# I just define simple function

def salam(to="world"):
    to = to.title().strip()
    print(f"Hello, {to}")

def main():
    x = input("Whats ur name? ")
    salam(x)
    salam()

main()