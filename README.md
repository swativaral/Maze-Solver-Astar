# Maze Solver using A* Search Algorithm

## Project Description
This project finds the shortest path through a maze using the A* Search Algorithm.

A* is a pathfinding algorithm that uses:
- **G(n):** Actual cost from the starting point.
- **H(n):** Estimated distance to the goal.
- **F(n):** Total cost (G + H).

## Algorithm Used
A* Search Algorithm with Manhattan Distance as the heuristic.

## Features
- Finds the shortest path from Start (S) to Goal (G).
- Avoids walls (#).
- Uses four-directional movement.
- Displays the final path using `*`.

## Technologies Used
- Python
- Heapq
- A* Search Algorithm

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Run:

```bash
python maze_solver.py
```

## Sample Output
```text
S * * # .
. # * # .
. . * * *
# # . # *
. . . . G
```

## Author
Swati Varal