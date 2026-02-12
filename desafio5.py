#5. Manipulação de Dados 

def dataManipulation(objectsArray):

    #Cria dicionário para somar valores por categoria
    valuebyCategory = {}

    for obj in objectsArray:
        if obj["categoria"] not in valuebyCategory:
            valuebyCategory[obj["categoria"]] = obj["valor"] #Adiciona categoria e seu valor
        else:
            valuebyCategory[obj["categoria"]] += obj["valor"] # Acresce o valor de uma categoria
    
    return valuebyCategory


#Teste Local

# objectsArray = [
#   { "categoria": "Alimentação", "valor": 10 },
#   { "categoria": "Transporte", "valor": 5 },
#   { "categoria": "Alimentação", "valor": 20 },
#   { "categoria": "Lazer", "valor": 50 }
# ]

# print(dataManipulation(objectsArray))