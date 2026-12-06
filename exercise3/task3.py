with open('input.txt', 'r') as file:
    lines = file.readlines()

matrix = []
for line in lines:
    if line.strip():
        row = [int(x) for x in line.split()]
        matrix.append(row)

rows = len(matrix)
cols = len(matrix[0])

visited = [[False] * cols for _ in range(rows)]

directions = [(-1,0), (1,0), (0,-1), (0,1)] #Направления для соседей

def get_figure(start_i, start_j):
    figure = [(start_i, start_j)]
    visited[start_i][start_j] = True
    queue = [(start_i, start_j)]
    
    while queue:
        i, j = queue.pop(0)
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < rows and 0 <= nj < cols and matrix[ni][nj] == 1 and not visited[ni][nj]:
                visited[ni][nj] = True
                figure.append((ni, nj))
                queue.append((ni, nj))
    
    return figure

squares = 0
circles = 0

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == 1 and not visited[i][j]:
            figure = get_figure(i, j)
            
            if len(figure) > 1:
                min_i = min(i for i, _ in figure)
                max_i = max(i for i, _ in figure)
                min_j = min(j for _, j in figure)
                max_j = max(j for _, j in figure)
                
                height = max_i - min_i + 1
                width = max_j - min_j + 1
                
                if height == width and len(figure) == height * width:
                    squares += 1
                else:
                    circles += 1

print(squares, circles)