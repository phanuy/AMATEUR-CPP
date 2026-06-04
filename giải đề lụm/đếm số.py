s=str(input())
for i in sorted(set(s)):
    print(i, s.count(i))
