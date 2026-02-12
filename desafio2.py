#Desafio 2 - Verificador de Palíndromo

def isPalindrome(word):

    #Inverte a palavra e compara com o original
    reverse = word[::-1]
    return word == reverse

#Teste Local
# word = input()
# print(isPalindrome(word))