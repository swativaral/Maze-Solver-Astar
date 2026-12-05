maze = [
    ['S', '.', '.', '#', '.'],
    ['.', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', 'G']
]
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
def get_neighbors(position, maze):
    row, col = position

    directions = [
        (0, 1),
        (0, -1),
        (1, 0),
        (-1, 0)
    ]

    neighbors = []

    for dr, dc in directions:
        r = row + dr
        c = col + dc

        if (0 <= r < len(maze) and
            0 <= c < len(maze[0]) and
            maze[r][c] != '#'):

            neighbors.append((r, c))

    return neighbors
print("Heuristic:", heuristic((0, 0), (4, 4)))

print("Neighbors:", get_neighbors((0, 0), maze))

import heapq

def astar(maze, start, goal):

    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}

    g_score = {start: 0}

    f_score = {
        start: heuristic(start, goal)
    }

    while open_list:

        current = heapq.heappop(open_list)[1]

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        for neighbor in get_neighbors(current, maze):

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float('inf')):

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g

                f_score[neighbor] = (
                    tentative_g + heuristic(neighbor, goal)
                )

                heapq.heappush(
                    open_list,
                    (f_score[neighbor], neighbor)
                )

    return None

start = (0, 0)
goal = (4, 4)

path = astar(maze, start, goal)

if path:
    for row in range(len(maze)):
        for col in range(len(maze[0])):

            if (row, col) in path:
                if maze[row][col] not in ['S', 'G']:
                    print('*', end=' ')
                else:
                    print(maze[row][col], end=' ')
            else:
                print(maze[row][col], end=' ')

        print()

else:
    print("No path found!")
