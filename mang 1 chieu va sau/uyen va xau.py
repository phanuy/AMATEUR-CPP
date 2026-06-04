s=str(input())
s1=str(input())
s=s.lower()
s1=s1.lower()
for i in range(len(s)):
    if s[i]<s1[i]:
        print('-1')
        exit()
    elif s[i]>s1[i]:
        print('1')
        exit()
print('0')
