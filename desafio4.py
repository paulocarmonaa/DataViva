#Desafio 4 - Validação de Parênteses

def validString(string):

    #Usa dicionário para mapear parênteses de abertura para fechamento
    #Pilha para controlar a ordem de fechamento (LIFO)
    pairs = { '[':']','{':'}','(':')'}
    stack = []

    for character in string:

        if character in pairs:
            stack.append(character) #Adiciona parênteses de abertura na pilha
        else:
            if stack:
                #Verifica se o parêntese de fechamento corresponde ao último de abertura na pilha
                if pairs[stack.pop()] != character:
                    print("Inválido")
                    return
            else:
                print("Inválido")
                return
            
    #Se a pilha está vazia todos os pares foram completos e a string é válida
    if not stack:
        print("Válido")
    else:
        print("Inválido")

    return

#Teste Local
# string = input()
# validString(string)