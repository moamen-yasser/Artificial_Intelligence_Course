# -----====//   \\====-----
# N-Queen Problem using a Genetic Algorithm  (Version 1: text output)
# By Dr. Mohammed Kazim
# -----====\\   //====-----
#
# Section 7 - Genetic Algorithms
# A board is a list of board_size numbers:
#   index = column, value = row of the queen in that column.
# Example (8 queens): [5, 2, 4, 6, 0, 3, 1, 7]
# Fitness = number of pairs of queens that do NOT attack each other.
# For 8 queens the best fitness is 28 (no conflicts).

import random


# ---== Settings ==---

board_size = 8                                        # size of the chessboard
max_fitness = board_size * (board_size - 1) // 2      # n(n-1)/2 = 28 for 8 queens
population_size = 30
mutation_rate = 0.1                                   # chance that a child is mutated
max_generations = 100
selection_type = 'roulette'                           # 'roulette' or 'tournament'
tournament_size = 3                                   # used with 'tournament'

# ---== End of settings ==---


def init_population():
    """Step 1 - Initialization: random boards (each value is a row 0..board_size-1)."""
    return [[random.randrange(board_size) for _ in range(board_size)]
            for _ in range(population_size)]


def calc_fitness(individual):
    """Step 2 - Fitness: max_fitness minus the number of attacking pairs.
    Two queens attack each other if they are in the same row,
    or on the same diagonal (row difference == column difference)."""
    conflicts = 0
    for i in range(board_size):
        for j in range(i + 1, board_size):
            same_row = individual[i] == individual[j]
            same_diagonal = abs(individual[i] - individual[j]) == j - i
            if same_row or same_diagonal:
                conflicts += 1
    return max_fitness - conflicts


def tournament_selection(population):
    """Step 3 - Selection (tournament): pick a few boards at random, keep the fittest."""
    tournament = random.sample(population, tournament_size)
    return max(tournament, key=lambda x: x[1])


def roulette_wheel_selection(population):
    """Step 3 - Selection (roulette wheel): the chance of being picked is
    proportional to the fitness, like a wheel with bigger slices for fitter boards."""
    total_fitness = sum(f for _, f in population)
    pick = random.uniform(0, total_fitness)
    running = 0
    for individual in population:
        running += individual[1]
        if running >= pick:
            return individual
    return population[-1]


def select_parent(population):
    if selection_type == 'tournament':
        return tournament_selection(population)
    return roulette_wheel_selection(population)


def crossover(parent1, parent2):
    """Step 4 - Single-point crossover: the start of parent 1 + the end of parent 2."""
    point = random.randint(1, board_size - 1)
    return parent1[:point] + parent2[point:]


def mutate(individual):
    """Step 5 - Mutation: swap the values at two random positions."""
    individual = individual[:]
    pos1, pos2 = random.sample(range(board_size), 2)
    individual[pos1], individual[pos2] = individual[pos2], individual[pos1]
    return individual


def solve_problem():
    # Each item of the population is a pair: (board, fitness)
    population = [(board, calc_fitness(board)) for board in init_population()]

    for generation in range(1, max_generations + 1):
        best_individual, best_fitness = max(population, key=lambda x: x[1])
        print(f'Generation {generation:3}: best fitness = {best_fitness}  {best_individual}')

        if best_fitness == max_fitness:
            print(f'\nSolution found in generation {generation}')
            break

        # Elitism: the best board goes to the next generation unchanged.
        new_population = [(best_individual, best_fitness)]

        # Fill the rest with children: selection -> crossover -> mutation.
        while len(new_population) < population_size:
            parent1 = select_parent(population)
            parent2 = select_parent(population)
            child = crossover(parent1[0], parent2[0])
            if random.random() <= mutation_rate:
                child = mutate(child)
            new_population.append((child, calc_fitness(child)))

        population = new_population

    best_individual, best_fitness = max(population, key=lambda x: x[1])
    print('Best solution:', best_individual,
          ' - Fitness', best_fitness, ' - Generation:', generation)


solve_problem()