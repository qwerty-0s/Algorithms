n = int(input())
lst = list(map(int, input().split(' ')))
f = lst[n-1]
s = lst[n-1]

while True:
    f = lst[lst[f]]
    s = lst[s]
    if f == s:
        break


s = lst[n-1]
while s != f:
    s = lst[s]
    f = lst[f]

print(s)