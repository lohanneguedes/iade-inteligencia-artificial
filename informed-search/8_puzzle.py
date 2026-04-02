from queue import PriorityQueue
import copy

# --- CONFIGURAÇÕES ---
GRID_SIZE = 3

# Estado objetivo
GOAL = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]]

# Estado inicial (podes alterar para testar)
START = [[1, 0, 3],
         [4, 2, 5],
         [7, 8, 6]]


# --- FUNÇÕES AUXILIARES ---
def to_key(state):
    """Converte list[list[int]] em tuplo de tuplos (hashable)."""
    return tuple(tuple(row) for row in state)

def clone(state):
    """Cria cópia do estado."""
    return [row[:] for row in state]

def print_state(state):
    """Mostra o tabuleiro no terminal."""
    for row in state:
        print(" ".join(str(x) if x != 0 else "_" for x in row))
    print("-" * 8)

def find_blank(state):
    """Devolve coordenadas do espaço vazio (0)."""
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            if state[i][j] == 0:
                return i, j
    return None


# --- HEURÍSTICAS ---
def h_misplaced_tiles(state):
    """Conta o número de peças fora do lugar."""
    misplaced = 0
    for i, row in enumerate(state):
        for j, val  in enumerate(row):
            if val != GOAL[i][j]:
                misplaced +=1

    return misplaced

def h_manhattan(state):
    """Soma das distâncias de Manhattan de cada peça até ao objetivo."""
    dist = 0
    dicionario = {}
    for i, row in enumerate(state):
        for j, val in enumerate(row):
            if val != 0: dicionario[val] = (i,j)
    for i, row in enumerate(state):
        for j, val in enumerate(GOAL):
            if val != 0: dist += abs(dicionario[val][0] - i) + abs(dicionario[val][0] - j)
    return dist

def h_zero(state):
    """Heurística nula (equivale ao Uniform Cost Search)."""
    return 0


# --- SUCESSORES ---
def generate_successors(state):
    """Devolve lista de estados possíveis ao mover o espaço vazio."""
    successors = []
    blank_r, blank_c = find_blank(state)
    moves = [(-1,0), (1,0), (0,-1), (0,1)]  # cima, baixo, esq, dir

    for dr, dc in moves:
        nr, nc = blank_r + dr, blank_c + dc
        if 0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE:
            new_state = clone(state)
            new_state[blank_r][blank_c], new_state[nr][nc] = new_state[nr][nc], new_state[blank_r][blank_c]
            successors.append(new_state)
    return successors


# --- A* ALGORITHM ---
def solve_a_star(start, heuristic_func):
    open_set = PriorityQueue()
    g = 0
    h = heuristic_func(start)
    open_set.put((g + h, g, start))

    came_from = {to_key(start): None}
    cost_so_far = {to_key(start): 0}
    visited = set()
    expanded = 0

    while not open_set.empty():
        f, g, current = open_set.get()
        expanded += 1
        cur_key = to_key(current)

        if cur_key in visited:
            continue
        visited.add(cur_key)

        if current == GOAL:
            print(f"Solução encontrada em {g} passos (nós expandidos: {expanded})")
            return reconstruct_path(came_from, cur_key)

        for succ in generate_successors(current):
            succ_key = to_key(succ)
            new_cost = cost_so_far[cur_key] + 1
            if succ_key not in cost_so_far or new_cost < cost_so_far[succ_key]:
                cost_so_far[succ_key] = new_cost
                came_from[succ_key] = cur_key
                f = new_cost + heuristic_func(succ)
                open_set.put((f, new_cost, succ))

    print("Sem solução encontrada.")
    return None


def reconstruct_path(came_from, goal_key):
    path = []
    current = goal_key
    while current is not None:
        state = [list(row) for row in current]
        path.append(state)
        current = came_from[current]
    path.reverse()
    return path


# --- EXECUÇÃO ---
if __name__ == "__main__":
    print("Estado inicial:")
    print_state(START)

    print("Escolhe a heurística:")
    print("1 - Heurística Nula (UCS)")
    print("2 - Peças Fora do Lugar")
    print("3 - Distância de Manhattan")
    choice = input(">> ")

    if choice == "1":
        heuristic = h_zero
    elif choice == "2":
        heuristic = h_misplaced_tiles
    else:
        heuristic = h_manhattan

    path = solve_a_star(START, heuristic)

    if path:
        print("\nCaminho da solução:")
        for step in path:
            print_state(step)
