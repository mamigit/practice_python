def main():
    x = int(input("Input your score: "))
    if 90 <= x <=100:
        print("Your Grade is A")
    elif 80 <= x < 90:
        print("Your geade is B")
    elif 70 <= x < 80:
        print("Your grade is C")
    elif 60 <= x < 70:
        print("Your grade is D")
    else:
        print("Your grade is F")

main()
