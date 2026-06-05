def fille_book(inpu):
    if inpu % 3 == 0 and inpu % 5 == 0:
        return "blzz"
    elif inpu % 3 == 0:
        return "anb"
    else:
        return "not find"


print(fille_book(int(input("take a number:\n"))))
