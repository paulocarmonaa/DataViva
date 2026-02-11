string = input()
characters = list(string)

stack = []

for character in characters:
    if character in ('[','{','('):
        stack.append(character)
    else:
        if stack:
            if character == ']':
                if stack.pop() == '[':
                    continue
            elif character == '}':
                if stack.pop() == '{':
                    continue
            elif character == ')':
                if stack.pop() == '(':
                    continue
            else:
                print("Inválido")
                exit()
        else:
            print("Inválido")
            exit()

if not stack:
    print("Válido")
else:
    print("Inválido")