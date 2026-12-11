def is_even(x):
    if x % 2 == 0:
        return True
    else:
        return False

def main():
    x = int(input("input ur num! "))
    if is_even(x) :
        print("Ur num is Even")
    else:
        print("Ur num is ODD")

main()
