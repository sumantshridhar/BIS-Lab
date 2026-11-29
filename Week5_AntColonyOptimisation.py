#ANT COLONY OPTIMISATION

#Job Assignment using ACO

import random

# Distance between locations
D = [
    [0, 1, 2, 3],
    [1, 0, 4, 5],
    [2, 4, 0, 6],
    [3, 5, 6, 0]
]

# Flow between facilities
F = [
    [0, 60, 50, 10],
    [60, 0, 30, 20],
    [50, 30, 0, 50],
    [10, 20, 50, 0]
]

# ACO parameters
N = 4
ANTS = 10
ITERATIONS = 50

ALPHA = 1       # Importance of pheromone
BETA = 2        # Importance of heuristic
RHO = 0.5       # Evaporation rate
Q = 100         # Pheromone deposit constant

# Initialize pheromone values
pheromone = [[1.0 for j in range(N)] for i in range(N)]

best_cost = float('inf')
best_assignment = None


# Calculate total assignment cost
def calculate_cost(assignment):
    cost = 0

    for i in range(N):
        for j in range(N):
            cost += D[assignment[i]][assignment[j]] * F[i][j]

    return cost


# Calculate heuristic information
def calculate_heuristic(facility, location, assignment):
    cost = 0

    # Calculate additional cost with already assigned facilities
    for other in range(facility):
        other_location = assignment[other]

        cost += (
            F[facility][other] * D[location][other_location]
            + F[other][facility] * D[other_location][location]
        )

    return 1 / (cost + 0.01)


# Select a location using probability
def select_location(facility, available, assignment):

    probabilities = []

    for location in available:

        p = pheromone[facility][location] ** ALPHA
        h = calculate_heuristic(facility, location, assignment) ** BETA

        probabilities.append(p * h)

    total = sum(probabilities)

    probabilities = [p / total for p in probabilities]

    return random.choices(available, weights=probabilities, k=1)[0]


# Main ACO algorithm
for iteration in range(ITERATIONS):

    for ant in range(ANTS):

        assignment = [-1] * N
        available = list(range(N))

        # Assign each facility to a location
        for facility in range(N):

            location = select_location(
                facility, available, assignment
            )

            assignment[facility] = location
            available.remove(location)

        # Calculate assignment cost
        current_cost = calculate_cost(assignment)

        # Update best solution
        if current_cost < best_cost:
            best_cost = current_cost
            best_assignment = assignment.copy()

    # Evaporate pheromone
    for i in range(N):
        for j in range(N):
            pheromone[i][j] *= (1 - RHO)

    # Deposit pheromone based on each ant's solution
    for ant in range(ANTS):

        # Generate another ant solution for reinforcement
        assignment = [-1] * N
        available = list(range(N))

        for facility in range(N):
            location = select_location(facility, available, assignment)
            assignment[facility] = location
            available.remove(location)

        cost = calculate_cost(assignment)

        # Better solutions deposit more pheromone
        for facility in range(N):
            location = assignment[facility]
            pheromone[facility][location] += Q / cost


# Display result
print("Best Assignment:", best_assignment)
print("Minimum Cost:", best_cost)