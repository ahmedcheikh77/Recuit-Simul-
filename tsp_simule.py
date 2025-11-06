import random, math

matrice = [
    [0, 2, 3, 3, 7, 7, 0, 1, 7, 2],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [3, 10, 0, 1, 4, 3, 3, 4, 2, 3],
    [3, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 7, 4, 2, 0, 7, 3, 2, 2, 7],
    [7, 3, 3, 15, 7, 0, 1, 0, 2, 10],
    [0, 7, 3, 7, 3, 1, 0, 2, 1, 3],
    [1, 15, 4, 7, 2, 0, 2, 0, 1, 10],
    [7, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [2, 2, 3, 4, 7, 10, 3, 10, 15, 0]
]

def distance_total(route):
    dist = 0
    for i in range(len(route) - 1):
        dist += matrice[route[i]][route[i + 1]]
    dist += matrice[route[-1]][route[0]]
    return dist

def simulated_annealing(T=1000, alpha=0.995, stop_T=0.01):
    n = len(matrice)
    current = list(range(n))
    random.shuffle(current)
    best = current[:]
    best_dist = distance_total(best)

    while T > stop_T:
        i, j = random.sample(range(n), 2)
        new_route = current[:]
        new_route[i], new_route[j] = new_route[j], new_route[i]
        delta = distance_total(new_route) - distance_total(current)
        if delta < 0 or random.random() < math.exp(-delta / T):
            current = new_route[:]
            if distance_total(current) < best_dist:
                best = current[:]
                best_dist = distance_total(current)
        T *= alpha
    return best, best_dist

best, dist = simulated_annealing()
print("Best route:", best)
print("Best distance:", dist)
