word=input()
count=0
ch=""
for i in word:
    if word.count(i)>count:
        count=word.count(i)
        ch=i
print(ch)
