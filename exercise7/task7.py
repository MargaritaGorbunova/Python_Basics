import sys

def solve():
    n, m = map(int, sys.stdin.readline().split())
    
    field = []
    for _ in range(n):
        row = list(map(int, sys.stdin.readline().split()))
        field.append(row)
    
    dp = [[0] * m for _ in range(n)]
    
    dp[0][0] = field[0][0]
    
    for j in range(1, m):
        dp[0][j] = dp[0][j-1] + field[0][j]
    
    for i in range(1, n):
        dp[i][0] = dp[i-1][0] + field[i][0]
    
    for i in range(1, n):
        for j in range(1, m):
            dp[i][j] = max(dp[i-1][j], dp[i][j-1]) + field[i][j]
    
    print(dp[n-1][m-1])

if __name__ == "__main__":
    solve()