s=input()
stack=[]
mapping={')':'(','}':'{',']':'['}
for char in s:
    if char in mapping:
        if not stack:
            print(False)
        top=stack.pop()
        if top!=mapping[char]:
            print(False)
            break
    else:
        stack.append(char)
print(not stack)