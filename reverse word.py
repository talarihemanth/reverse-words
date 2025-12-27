def reverse_word(s):
    s=s.split()
    out=[]
    for i in range(len(s)):
        out.append(s.pop())
    return"  " .join(out)
s=input("enter the number :")
print(reverse_word(s))
    
    
    
        