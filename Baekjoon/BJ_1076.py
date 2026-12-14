import sys
input = sys.stdin.readline
resistance = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}
ans = 0
color1 = input().strip()
ans += resistance[color1] * 10
color2 = input().strip()
ans += resistance[color2]
color3 = input().strip()
ans *= 10 ** resistance[color3]
print(ans)

