text=input("enter a word:")
count=0
vowels="aeiouAEIOU"
for i in text:
    if i in vowels:
        count+=1
print(count)
