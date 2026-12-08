word=input()
letter=0
space=0
special=0
digit=0
for i in word:
    if i.isalpha():
        letter+=1
    elif i.isdigit():
        digit+=1
    elif i==" ":
        space+=1
    else:
        special+=1
print("alphabet:",letter)
print("digits:",digit)
print("special char:",special)
print("space:",space)

    
