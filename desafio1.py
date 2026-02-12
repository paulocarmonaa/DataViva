#Desafio 1 - FizzBuzz

for i in range(1,101):
    
    if i % 15 == 0: #Verifica múltiplos de 3 e 5 primeiro para evitar sobreposiçãocl
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
       print(i)
        
