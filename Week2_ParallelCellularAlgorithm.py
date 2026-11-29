#PARALLEL CELLULAR ALGORITHM

import random

# Parameters
ROWS = 10
COLS = 10
ITERATIONS = 5

# Fitness function
def fitness(x):
    return x**2 - 4*x + 4

# Create initial grid
def create_grid():
    grid = []

    for i in range(ROWS):
        row = []

        for j in range(COLS):
            row.append(random.randint(-10, 10))

        grid.append(row)

    return grid

# Get neighbours of a cell
def get_neighbors(grid, i, j):
    neighbors = []

    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:

            ni = i + di
            nj = j + dj

            # Check if cell is inside the grid
            if 0 <= ni < ROWS and 0 <= nj < COLS:

                # Dont include central cell
                if not (di == 0 and dj == 0):
                    neighbors.append(grid[ni][nj])

    return neighbors

# Initial population
grid = create_grid()

# PCA loop
for iteration in range(ITERATIONS):

    new_grid = []

    for i in range(ROWS):

        new_row = []

        for j in range(COLS):

            # Get neighbouring cells
            neighbors = get_neighbors(grid, i, j)

            # Update cell using average of neighbours
            new_value = sum(neighbors) / len(neighbors)

            # Add new value to the row
            new_row.append(new_value)

        # Add new row to new grid
        new_grid.append(new_row)

    # Replace old grid with new grid
    grid = new_grid

    # Find best cell
    best_x = min(
        (x for row in grid for x in row),
        key=fitness
    )

    print("Iteration:", iteration + 1)
    print("Best x:", best_x)
    print("Fitness:", fitness(best_x))