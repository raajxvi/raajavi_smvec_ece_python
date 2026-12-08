##a=input()
##vowels=0
##consonants=0
##for ch in a:
##    if ch.isalpha():
##        if ch.lower() in "aeiou":
##            
##            vowels+=1
##        else:
##            consonants+=1
##print("vowels count:",vowels)
##print("consonants count:",consonants)
        

a=input()
vowels="aeiouAEIOU"
count=0
consonants=0
for ch in a:
    if a==vowels:
        count+=1
    else:
        consonants+=1
print("vowels count:",count)
print("consonants count:",consonants)
