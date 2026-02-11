numbers = list(map(int,input().split()))  

elements = set()

for element in numbers:
    if element in elements:
        print(element)
        break
    else:
        elements.add(element)