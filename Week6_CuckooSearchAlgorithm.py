#CUCKOO SEARCH ALGORITHM

#Job Assignment using CSA

import random
import math

random.seed(42)

# Rows represent jobs
# Columns represent processors

time_matrix = [
    [8, 4, 6, 7],
    [5, 9, 3, 6],
    [7, 5, 8, 4],
    [6, 3, 7, 5]
]

NUM_JOBS = 4
NUM_NESTS = 20
ITERATIONS = 200
PA = 0.25
BETA = 1.5


def calculate_fitness(assignment):

    total_time = 0

    # Add the execution time of every job
    for job in range(NUM_JOBS):

        processor = assignment[job]

        total_time += time_matrix[job][processor]

    return total_time


def levy_flight():

    sigma = (
        math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2)
        / (
            math.gamma((1 + BETA) / 2)
            * BETA
            * 2 ** ((BETA - 1) / 2)
        )
    ) ** (1 / BETA)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / BETA))


def generate_new_solution(assignment):

    # Copy the existing assignment
    new_assignment = assignment.copy()

    # Levy Flight decides how many swaps to perform
    swaps = 1 + min(3, int(abs(levy_flight())))

    for i in range(swaps):

        # Select two random job positions
        a, b = random.sample(range(NUM_JOBS), 2)

        # Swap the processors assigned to these jobs
        new_assignment[a], new_assignment[b] = (
            new_assignment[b], new_assignment[a]
        )

    return new_assignment

nests = []

for i in range(NUM_NESTS):

    # Every nest is a random processor assignment
    assignment = list(range(NUM_JOBS))

    random.shuffle(assignment)

    nests.append(assignment)


# Store the best solution found so far
best_assignment = min(nests, key=calculate_fitness)

best_time = calculate_fitness(best_assignment)


for iteration in range(ITERATIONS):

    for i in range(NUM_NESTS):

        # Generate a new cuckoo solution
        new_assignment = generate_new_solution(nests[i])

        # Select a random existing nest
        j = random.randrange(NUM_NESTS)

        # Compare the fitness values
        if calculate_fitness(new_assignment) < calculate_fitness(nests[j]):

            # Replace the weaker nest
            nests[j] = new_assignment


    number_to_abandon = int(PA * NUM_NESTS)

    # Sort nests from worst to best
    worst_nests = sorted(
        range(NUM_NESTS),
        key=lambda i: calculate_fitness(nests[i]),
        reverse=True
    )

    # Replace the worst nests with new random assignments
    for i in worst_nests[:number_to_abandon]:

        new_assignment = list(range(NUM_JOBS))
        random.shuffle(new_assignment)

        nests[i] = new_assignment


    current_best = min(nests, key=calculate_fitness)
    current_time = calculate_fitness(current_best)

    if current_time < best_time:

        best_assignment = current_best.copy()
        best_time = current_time


for job in range(NUM_JOBS):

    processor = best_assignment[job]

    print(
        "Job", job + 1,
        "-> Processor", processor + 1,
        "| Execution Time:",
        time_matrix[job][processor]
    )

print("Minimum Total Execution Time:", best_time)