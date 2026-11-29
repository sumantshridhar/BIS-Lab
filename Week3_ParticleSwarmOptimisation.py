#PARTICLE SWARM OPTIMISATION

import random

# Parameters
PARTICLES = 10
ITERATIONS = 5

# PSO constants
W = 0.5   #INITIAL INERTIA
C1 = 1.5  #PERSONAL INFLUENCE
C2 = 1.5   #SOCIAL INFLUENCE

# Fitness function
def fitness(x):
    return x**2 - 4*x + 4

# Create initial swarm of particles
positions = []
velocities = []

for i in range(PARTICLES):
    positions.append(random.uniform(-10, 10))
    velocities.append(0)

# Set personal best positions
pbest = positions.copy()

# Find global best position
gbest = min(pbest, key=fitness)

# PSO loop
for iteration in range(ITERATIONS):

    for i in range(PARTICLES):

        # Generate random numbers
        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - positions[i])
            + C2 * r2 * (gbest - positions[i])
        )

        # Update position
        positions[i] = positions[i] + velocities[i]

        # Update personal best
        if fitness(positions[i]) < fitness(pbest[i]):
            pbest[i] = positions[i]

    # Update global best
    gbest = min(pbest, key=fitness)

    # Display result
    print("Iteration:", iteration + 1)
    print("Best x:", gbest)
    print("Fitness:", fitness(gbest))