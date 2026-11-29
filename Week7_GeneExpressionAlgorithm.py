#GENE EXPRESSION PROGRAMMING

import random

# 1. DATASET

X = [1, 2, 3, 4, 5]
Y = [3, 7, 13, 21, 31]

# 2. GEP SETTINGS

POPULATION_SIZE = 100
GENERATIONS = 6

HEAD_LENGTH = 6
TAIL_LENGTH = HEAD_LENGTH + 1

CHROMOSOME_LENGTH = HEAD_LENGTH + TAIL_LENGTH

FUNCTIONS = ['+', '-', '*']
TERMINALS = ['x', '1', '2']

random.seed(42)

# 3. CREATE CHROMOSOME


def create_chromosome():

    head = [
        random.choice(FUNCTIONS + TERMINALS)
        for _ in range(HEAD_LENGTH)
    ]

    tail = [
        random.choice(TERMINALS)
        for _ in range(TAIL_LENGTH)
    ]

    return head + tail

# 4. DECODE CHROMOSOME

def decode(chromosome, x):

    position = [0]

    def build_expression():

        symbol = chromosome[position[0]]
        position[0] += 1

        if symbol == 'x':
            return x, 'x'

        if symbol == '1':
            return 1, '1'

        if symbol == '2':
            return 2, '2'

        left_value, left_expression = build_expression()
        right_value, right_expression = build_expression()

        if symbol == '+':
            value = left_value + right_value

        elif symbol == '-':
            value = left_value - right_value

        else:
            value = left_value * right_value

        expression = (
            '(' + left_expression + ' ' +
            symbol + ' ' + right_expression + ')'
        )

        return value, expression

    try:
        value, expression = build_expression()

        if abs(value) > 1000000:
            return 1000000, expression

        return value, expression

    except (OverflowError, RecursionError):
        return 1000000, "Invalid expression"


# 5. FITNESS FUNCTION

def fitness(chromosome):

    error = 0

    for x, actual in zip(X, Y):

        predicted, expression = decode(chromosome, x)

        error += abs(actual - predicted)

    return error

# 6. SELECTION

def selection(population):

    candidates = random.sample(population, 3)

    return min(candidates, key=fitness)

# 7. MUTATION

def mutation(chromosome):

    new_chromosome = chromosome.copy()

    for i in range(CHROMOSOME_LENGTH):

        if random.random() < 0.05:

            if i < HEAD_LENGTH:
                new_chromosome[i] = random.choice(
                    FUNCTIONS + TERMINALS
                )
            else:
                new_chromosome[i] = random.choice(TERMINALS)

    return new_chromosome

# 8. RECOMBINATION

def recombination(parent1, parent2):

    child = parent1.copy()

    point = random.randint(1, HEAD_LENGTH - 1)

    child[:point] = parent2[:point]

    point = random.randint(
        HEAD_LENGTH + 1, CHROMOSOME_LENGTH - 1
    )

    child[point:] = parent2[point:]

    return child

# 9. INITIALIZE POPULATION

population = [
    create_chromosome()
    for _ in range(POPULATION_SIZE)
]


# 10. MAIN GEP LOOP

for generation in range(GENERATIONS):

    population.sort(key=fitness)

    best = population[0]

    print(
        "Generation:", generation + 1,
        "| Best Error:", fitness(best)
    )

    new_population = [best.copy()]

    while len(new_population) < POPULATION_SIZE:

        parent1 = selection(population)
        parent2 = selection(population)

        child = recombination(parent1, parent2)

        child = mutation(child)

        new_population.append(child)

    population = new_population

# 11. DISPLAY FINAL RESULT


population.sort(key=fitness)

best = population[0]

# Get the readable mathematical expression
predicted, expression = decode(best, 1)

print("\n========== FINAL RESULT ==========")


print("Approximated Function:")
print("y =", expression)

print("Final Error:", fitness(best))

print("\n========== PREDICTIONS ==========")

for x, actual in zip(X, Y):

    predicted, expression = decode(best, x)

    print(
        "x =", x,
        "| Actual =", actual,
        "| Predicted =", predicted
    )