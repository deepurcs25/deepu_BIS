import random

n = 10
iterations = 50
lb = -10
ub = 10

wolves = [random.uniform(lb, ub) for _ in range(n)]

def fitness(x):
    return x ** 2

for t in range(iterations):
    wolves.sort(key=fitness)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - 2 * t / iterations

    for i in range(n):
        r1 = random.random()
        r2 = random.random()
        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        D1 = abs(C1 * alpha - wolves[i])
        X1 = alpha - A1 * D1

        r1 = random.random()
        r2 = random.random()
        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        D2 = abs(C2 * beta - wolves[i])
        X2 = beta - A2 * D2

        r1 = random.random()
        r2 = random.random()
        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        D3 = abs(C3 * delta - wolves[i])
        X3 = delta - A3 * D3

        new_pos = (X1 + X2 + X3) / 3
        wolves[i] = max(lb, min(ub, new_pos))

best_solution = min(wolves, key=fitness)
print("Best Solution:", best_solution)
print("Minimum Fitness:", fitness(best_solution))
