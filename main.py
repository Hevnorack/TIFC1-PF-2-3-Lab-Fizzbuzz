Numero = 1

while Numero <= 1000:
    if Numero % 3 == 0 and Numero % 5 == 0:
        print("Fizzbuzz")

    elif Numero % 3 == 0:
        print("Fizz")

    elif Numero % 5 == 0:
        print("Buzz")
        
    else:
        print(Numero)

    Numero = Numero + 1           