def multiply(*number):
    print(number)


multiply(1, 2, 3, 4, 5)


def multiply(**numbers):
    print(numbers['id'])


multiply(id=1, name="sam", age=18)
