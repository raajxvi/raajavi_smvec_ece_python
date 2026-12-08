##s=input()
##words=s.split()
##result=""
##for i in words:
##    result+=(i[0].upper()+".")
##print(result)


name=input()
words=name.split()
result=""
for i in words:
    result+=i[0].upper()+"."
print(result[:-1])
