s=input()
s=s.lower()
na='aoyeui'
d=''
for i in s:
    if i not in na:
        d+='.'+i
print(d)
