
#GENETIC ALGORITHMS FOR OPTIMISATION

import random

# Parameters
POPULATION = 10
MUTATION = 0.1
CROSSOVER_RATE = 0.8
GENERATION = 5

# Fitness function
def fitness(x):
    return -x**2 + 7*x + 10

# Create a random chromosome
def create_individual():
    return [random.randint(0, 1) for _ in range(5)]

# Convert binary to decimal
def decimal(ind):
    return int(''.join(map(str, ind)), 2)

# Select the better of two random individuals
def selection(population):
    a = random.choice(population)
    b = random.choice(population)

    if fitness(decimal(a)) > fitness(decimal(b)):
        return a
    return b

# Crossover
def crossover(p1, p2):
    point = random.randint(1, 4)

    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]

    return c1, c2

# Mutation
def mutation(individual):
    for i in range(5):
        if random.random() < MUTATION:
            individual[i] = 1 - individual[i]
    return individual

# Initial population
population = [create_individual() for _ in range(POPULATION)]

# GA loop
for g in range(GENERATION):

    new_population = []

    while len(new_population) < POPULATION:

        # Selection
        p1 = selection(population)
        p2 = selection(population)

        # Crossover
        if random.random() < CROSSOVER_RATE:
            c1, c2 = crossover(p1, p2)
        else:
            c1, c2 = p1.copy(), p2.copy()

        # Mutation
        c1 = mutation(c1)
        c2 = mutation(c2)

        new_population.append(c1)

        if len(new_population) < POPULATION:
            new_population.append(c2)

    population = new_population

    # Find best
    best = max(population, key=lambda x: fitness(decimal(x)))

    print("Generation:", g + 1)
    print("Best x:", decimal(best))
    print("Fitness:", fitness(decimal(best)))