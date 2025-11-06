import math
import random

tasks = ['A', 'B', 'C', 'D']
times = {'A': 3, 'B': 5, 'C': 2, 'D': 7}

def cost(order):
    return sum(times[t] for t in order)

def random_neighbor(order):
    i, j = random.sample(range(len(order)), 2)
    new_order = order[:]
    new_order[i], new_order[j] = new_order[j], new_order[i]
    return new_order

def simulated_annealing(tasks, T=100, cooling=0.95, min_T=0.01):
    current = tasks[:]
    best = current[:]
    while T > min_T:
        neighbor = random_neighbor(current)
        delta = cost(neighbor) - cost(current)
        if delta < 0 or random.random() < math.exp(-delta / T):
            current = neighbor
        if cost(current) < cost(best):
            best = current[:]
        T *= cooling
    return best, cost(best)

best_order, best_cost = simulated_annealing(tasks)
print("Simulated Annealing → Best order:", best_order, "Cost:", best_cost)
