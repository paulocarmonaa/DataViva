#Desafio 3 - Encontrar Duplicados

def duplicateNumber(numbers):

    #Set para checar duplicados em O(1)
    seen = set()

    for number in numbers:
        if number in seen:
            return(number)
        seen.add(number)

#Teste Local
# numbers = list(map(int,input().split())) 
# print(duplicateNumber(numbers))
