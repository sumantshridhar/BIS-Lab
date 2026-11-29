#GREY WOLF OPTIMISATION

import random

# Parameters
WOLVES = 10
DIMENSIONS = 2
ITERATIONS = 5

# Fitness function
def fitness(position):
    total = 0
    for j in range(DIMENSIONS):
        total = total + (position[j] - 2) ** 2
    return total

# Randomly initialize wolf positions
wolves = []
for i in range(WOLVES):
    position = []
    for j in range(DIMENSIONS):
        position.append(random.uniform(-10, 10))
    wolves.append(position)

# GWO algorithm
for iteration in range(ITERATIONS):

    # Calculate fitness and rank wolves
    ranked = sorted(wolves, key=fitness)

    alpha = ranked[0]
    beta = ranked[1]
    delta = ranked[2]

    # Update parameter a from 2 to 0
    a = 2 - iteration * (2 / (ITERATIONS - 1))

    # Update positions of wolves
    new_wolves = []

    for wolf in wolves:
        new_position = []

        for j in range(DIMENSIONS):

            # Calculate position using Alpha
            A1 = 2 * a * random.random() - a
            C1 = 2 * random.random()
            X1 = alpha[j] - A1 * abs(C1 * alpha[j] - wolf[j])

            # Calculate position using Beta
            A2 = 2 * a * random.random() - a
            C2 = 2 * random.random()
            X2 = beta[j] - A2 * abs(C2 * beta[j] - wolf[j])

            # Calculate position using Delta
            A3 = 2 * a * random.random() - a
            C3 = 2 * random.random()
            X3 = delta[j] - A3 * abs(C3 * delta[j] - wolf[j])

            # Average of three positions
            value = (X1 + X2 + X3) / 3
            new_position.append(value)

        new_wolves.append(new_position)

    wolves = new_wolves

    # Display the best wolf
    best = min(wolves, key=fitness)

    print("Iteration:", iteration + 1)
    print("Best x:", best[0])
    print("Fitness:", fitness(best))
    print()