import sys
input = sys.stdin.readline
ans = 0
for i in range(8):
    line = input().strip()
    if i & 1 == 0:
        st = 0
    else:
        st = 1
    for j in range(st, 8, 2):
        if line[j] == "F":
            ans += 1
print(ans)
