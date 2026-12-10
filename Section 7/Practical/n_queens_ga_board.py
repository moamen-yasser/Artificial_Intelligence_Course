# -----====//   \\====-----
# N-Queen Problem using a Genetic Algorithm  (Version 2: chessboard view)
# By Dr. Mohammed Kazim
# -----====\\   //====-----
#
# Section 7 - Genetic Algorithms
# Same algorithm as Version 1, but it also draws the boards with matplotlib.
#
# Tutorial view (tutorial_view = True): every generation opens a window that
# shows the boards of that generation one by one.
#   Right arrow = next board      Left arrow = previous board
#   n           = next generation Esc        = skip the tutorial
# At the end, the best board is drawn.
#
# Needs matplotlib:  pip install matplotlib

import random
import matplotlib.pyplot as plt


# ---== Settings ==---

board_size = 8                                        # size of the chessboard
max_fitness = board_size * (board_size - 1) // 2      # n(n-1)/2 = 28 for 8 queens
population_size = 30
mutation_rate = 0.1                                   # chance that a child is mutated
max_generations = 100
selection_type = 'roulette'                           # 'roulette' or 'tournament'
tournament_size = 3                                   # used with 'tournament'
tutorial_view = True                                  # True / False

# ---== End of settings ==---


# ---------------- Genetic algorithm (same as Version 1) ----------------

def init_population():
    """Step 1 - Initialization: random boards (each value is a row 0..board_size-1)."""
    return [[random.randrange(board_size) for _ in range(board_size)]
            for _ in range(population_size)]


def count_conflicts(individual):
    """Number of pairs of queens that attack each other (same row or same diagonal)."""
    conflicts = 0
    for i in range(board_size):
        for j in range(i + 1, board_size):
            if individual[i] == individual[j] or abs(individual[i] - individual[j]) == j - i:
                conflicts += 1
    return conflicts


def calc_fitness(individual):
    """Step 2 - Fitness: pairs of queens that do NOT attack each other."""
    return max_fitness - count_conflicts(individual)


def tournament_selection(population):
    """Step 3 - Selection (tournament)."""
    tournament = random.sample(population, tournament_size)
    return max(tournament, key=lambda x: x[1])


def roulette_wheel_selection(population):
    """Step 3 - Selection (roulette wheel): chance proportional to fitness."""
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
    """Step 4 - Single-point crossover."""
    point = random.randint(1, board_size - 1)
    return parent1[:point] + parent2[point:]


def mutate(individual):
    """Step 5 - Mutation: swap two positions."""
    individual = individual[:]
    pos1, pos2 = random.sample(range(board_size), 2)
    individual[pos1], individual[pos2] = individual[pos2], individual[pos1]
    return individual


# ---------------- Drawing ----------------

def draw_board(ax, individual, title):
    """Draw one board: grey/white squares and a queen in each column."""
    ax.clear()
    for row in range(board_size):
        for col in range(board_size):
            color = '#BBBBBB' if (row + col) % 2 else 'white'
            ax.add_patch(plt.Rectangle((col, row), 1, 1, facecolor=color, edgecolor='#888888'))
    for col, row in enumerate(individual):
        ax.text(col + 0.5, row + 0.5, '♛', ha='center', va='center', fontsize=26)
    ax.set_xlim(0, board_size)
    ax.set_ylim(board_size, 0)                 # row 0 at the top, like the book
    ax.set_xticks([c + 0.5 for c in range(board_size)])
    ax.set_xticklabels(range(board_size))
    ax.set_yticks([r + 0.5 for r in range(board_size)])
    ax.set_yticklabels(range(board_size))
    ax.xaxis.tick_top()
    ax.set_aspect('equal')
    ax.set_title(title, fontsize=11)


def browse_generation(population, generation, best_fitness):
    """Show every board of one generation; the keys move between them.
    Returns False if the user pressed Esc (skip the rest of the tutorial)."""
    state = {'index': 0, 'continue': True}
    fig, ax = plt.subplots(figsize=(6, 7))
    fig.text(0.5, 0.02, 'Right = Next   Left = Previous   n = Next generation   Esc = Skip tutorial',
             ha='center', fontsize=8)

    def show():
        individual, fitness = population[state['index']]
        title = (f'Generation: [{generation}]  -  Best fitness: {best_fitness}\n'
                 f'Individual no. ({state["index"] + 1}) of {len(population)}\n'
                 f'Positions: {individual}\n'
                 f'Conflicts = {count_conflicts(individual)}  -  Fitness = {fitness}')
        draw_board(ax, individual, title)
        fig.canvas.draw_idle()

    def on_key(event):
        if event.key == 'right':
            state['index'] = (state['index'] + 1) % len(population)
            show()
        elif event.key == 'left':
            state['index'] = (state['index'] - 1) % len(population)
            show()
        elif event.key == 'n':
            plt.close(fig)
        elif event.key == 'escape':
            state['continue'] = False
            plt.close(fig)

    fig.canvas.mpl_connect('key_press_event', on_key)
    show()
    plt.show()                                  # waits until the window is closed
    return state['continue']


# ---------------- Main loop ----------------

def solve_problem():
    global tutorial_view
    population = [(board, calc_fitness(board)) for board in init_population()]

    for generation in range(1, max_generations + 1):
        best_individual, best_fitness = max(population, key=lambda x: x[1])

        if tutorial_view:
            tutorial_view = browse_generation(population, generation, best_fitness)

        if best_fitness == max_fitness:
            print(f'Solution found in generation {generation}')
            break

        new_population = [(best_individual, best_fitness)]       # elitism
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

    # Draw the final best board.
    fig, ax = plt.subplots(figsize=(6, 6.6))
    draw_board(ax, best_individual,
               f'Best solution (generation {generation})\n'
               f'Positions: {best_individual}  -  Fitness = {best_fitness}')
    plt.show()


solve_problem()