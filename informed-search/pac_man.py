import pygame
import random
from collections import deque
from queue import PriorityQueue
import math

# Inicializar pygame
pygame.init()

# Definir constantes
GRID_SIZE = 10
CELL_SIZE = 50
PACMAN_COLOR = (255, 255, 0)
GHOST_COLOR = (255, 0, 0)
WALL_COLOR = (0, 0, 255)
PILL_COLOR = (0, 255, 0)
BACKGROUND_COLOR = (0, 0, 0)
PATH_COLOR = (255, 255, 255)

# Definir posições iniciais [x, y]
pacman_position = [0, 0]
ghost_positions = [[8, 8], [8, 1]]
pill_positions = [[4, 5]]
visited_positions = []


# Definir paredes (Exemplo: [(1,1), (2,3)] são posições com muros)
walls = [(3, 3), (4, 4), (6, 6), (7, 7), (2, 5), (5, 2)]

# Definir o ecrã
screen = pygame.display.set_mode((GRID_SIZE * CELL_SIZE, GRID_SIZE * CELL_SIZE))
pygame.display.set_caption('Pac-Man Turn-Based')

# Definir o score inicial
score = 0

# Função para verificar se uma posição é válida
def is_valid_position(position):
    x, y = position
    return 0 <= x < GRID_SIZE and 0 <= y < GRID_SIZE and (x, y) not in walls

# Função para desenhar o Pac-Man
def draw_pacman(position):
    x, y = position
    center_x = y * CELL_SIZE + CELL_SIZE // 2
    center_y = x * CELL_SIZE + CELL_SIZE // 2
    pygame.draw.circle(screen, PACMAN_COLOR, (center_x, center_y), CELL_SIZE // 2)
    pygame.draw.polygon(screen, BACKGROUND_COLOR, [(center_x, center_y), 
                                                   (center_x + CELL_SIZE // 2, center_y - CELL_SIZE // 4), 
                                                   (center_x + CELL_SIZE // 2, center_y + CELL_SIZE // 4)])

# Função para desenhar um fantasma
def draw_ghost(position):
    x, y = position
    center_x = y * CELL_SIZE + CELL_SIZE // 2
    center_y = x * CELL_SIZE + CELL_SIZE // 2
    # Desenhar corpo do fantasma
    pygame.draw.circle(screen, GHOST_COLOR, (center_x, center_y - CELL_SIZE // 6), CELL_SIZE // 2)
    pygame.draw.rect(screen, GHOST_COLOR, (center_x - CELL_SIZE // 2, center_y - CELL_SIZE // 6, CELL_SIZE, CELL_SIZE // 2))

# Função para desenhar o jogo
def draw_game():
    screen.fill(BACKGROUND_COLOR)
    draw_path(path_to_draw, (255,255,255))
    
    # Desenhar paredes
    for wall in walls:
        x, y = wall
        pygame.draw.rect(screen, WALL_COLOR, (y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Desenhar Pac-Man
    draw_pacman(pacman_position)

    # Desenhar fantasmas
    for ghost in ghost_positions:
        draw_ghost(ghost)

    # Desenhar a pílula
    for pos in pill_positions:
        pygame.draw.circle(screen, PILL_COLOR, 
                        (pos[1] * CELL_SIZE + CELL_SIZE // 2, 
                         pos[0] * CELL_SIZE + CELL_SIZE // 2), CELL_SIZE // 4)
    
    # Desenhar o layout do labirinto (linhas)
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            pygame.draw.rect(screen, (50, 50, 50), (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

    # Mostrar o score
    font = pygame.font.Font(None, 36)
    score_text = font.render(f'Score: {score}', True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()


# Função para mover Pac-Man
def move_pacman_reative():
    global score
    move = random.choice(['UP', 'DOWN', 'LEFT', 'RIGHT'])
    if move == 'UP':
        new_position = [pacman_position[0] - 1, pacman_position[1]]
    elif move == 'DOWN':
        new_position = [pacman_position[0] + 1, pacman_position[1]]
    elif move == 'LEFT':
        new_position = [pacman_position[0], pacman_position[1] - 1]
    elif move == 'RIGHT':
        new_position = [pacman_position[0], pacman_position[1] + 1]

        # Verificar se a nova posição é válida
    if is_valid_position(new_position):
        pacman_position[:] = new_position
    

    
# Função para mover Pac-Man
def move_pacman_models():
    global score
    move = random.choice(['UP', 'DOWN', 'LEFT', 'RIGHT'])
    if move == 'UP':
        new_position = [pacman_position[0] - 1, pacman_position[1]]
    elif move == 'DOWN':
        new_position = [pacman_position[0] + 1, pacman_position[1]]
    elif move == 'LEFT':
        new_position = [pacman_position[0], pacman_position[1] - 1]
    elif move == 'RIGHT':
        new_position = [pacman_position[0], pacman_position[1] + 1]

    if is_valid_position(new_position):
        for i in ghost_positions:
            diff_position = [i[0] - pacman_position[0], i[1] - pacman_position[1]]
            if diff_position == [-1, 0]:
                new_position = [pacman_position[0] + 1, pacman_position[1]]
            if diff_position == [1, 0]:
                new_position = [pacman_position[0] - 1, pacman_position[1]]
            if diff_position == [0, -1]:
                new_position = [pacman_position[0], pacman_position[1] + 1]
            if diff_position == [0, 1]:
                new_position = [pacman_position[0], pacman_position[1] - 1]

        if new_position not in visited_positions:    
            pacman_position[:]= new_position
            visited_positions.append(new_position)        

# BFS
def move_pacman_bfs():
    q = deque()
    q.append(tuple(pacman_position))
    visited = []
    came_from = {tuple(pacman_position): None}

    while q:
        position = q.popleft()

        if check_pos_pill(list(position)):
            path = []
            while position is not None:
                path.append(position)
                position = came_from[position]
            path.reverse
            return path   

        if position in visited:
            continue
        visited.append(position)

        neighbours = [(position[0] - 1, position[1]),           # UP
                      (position[0] + 1, position[1]),           # DOWN
                      (position[0], position[1] - 1),           # LEFT
                      (position[0], position[1] + 1)]           # RIGHT
        
        for n in neighbours:
            if is_valid_position(n) and n not in visited:
                if n not in came_from:
                    came_from[n] = position
                    q.append(n)
        
    return []

 
def move_pacman_dfs():
    stack = []
    stack.append(tuple(pacman_position))
    visited = []
    came_from = {tuple(pacman_position): None}

    while stack:
        position = stack.pop()

        if check_pos_pill(list(position)):
            path = []
            while position is not None:
                path.append(position)
                position = came_from[position]
            
            return path   

        if position in visited:
            continue
        visited.append(position)

        neighbours = [(position[0] - 1, position[1]),           # UP
                      (position[0] + 1, position[1]),           # DOWN
                      (position[0], position[1] - 1),           # LEFT
                      (position[0], position[1] + 1)]           # RIGHT
        
        for n in neighbours:
            if is_valid_position(n) and n not in visited:
                if n not in came_from:
                    came_from[n] = position
                    stack.append(n)

def heuristica(position, pill_position):
      return  abs(position[0] - pill_position[0]) + abs(position[1] - pill_position[1])      


def get_cell_cost(position, ghost_positions):
    # Custo base
    cost = 1
    
    # Aumentar custo se a célula for adjacente a um fantasma
    for gx, gy in ghost_positions:
        if abs(position[0] - gx) + abs(position[1] - gy) == 1:  # Manhattan distance = 1
            cost = 5  # penalização por risco
            break
    
    return cost

def move_pacman_ucs():
    pq = PriorityQueue()
    pq.put((0, tuple(pacman_position)))
    visited = []
    came_from = {tuple(pacman_position): None}
    cost_so_far = {tuple(pacman_position): 0}

    while not pq.empty(): 
        item = pq.get()
        position = item[1]
        cost = item[0]

        if check_pos_pill(list(position)):
            path = []
            while position is not None:
                path.append(position)
                position = came_from[position]
        
            return path   
        
        if position in visited :
            continue
        visited.append(position)
        
        neighbours = [(position[0] - 1, position[1]),           # UP
                      (position[0] + 1, position[1]),           # DOWN
                      (position[0], position[1] - 1),           # LEFT
                      (position[0], position[1] + 1)]           # RIGHT
        
        for n in neighbours:
            if is_valid_position(n) and n not in visited:
                current_cost = cost_so_far[position] + 1 + heuristica(position, pill_positions[0])
                if n not in cost_so_far or current_cost < cost_so_far[n] :
                    cost_so_far[n] = current_cost
                    came_from[n] = position
                    pq.put((current_cost, n))
    return []                 


# Função para mover fantasmas aleatoriamente
def move_ghosts():
    for ghost in ghost_positions:
        move = random.choice(['UP', 'DOWN', 'LEFT', 'RIGHT'])
        if move == 'UP':
            new_position = [ghost[0] - 1, ghost[1]]
        elif move == 'DOWN':
            new_position = [ghost[0] + 1, ghost[1]]
        elif move == 'LEFT':
            new_position = [ghost[0], ghost[1] - 1]
        elif move == 'RIGHT':
            new_position = [ghost[0], ghost[1] + 1]

        # Verificar se a nova posição é válida
        if is_valid_position(new_position):
            ghost[:] = new_position

# Função para verificar se o Pac-Man se mover para a posicao pos come a pílula
def check_pos_pill(position):
    global score
    for pos in pill_positions:
        if position == pos:
            #pill_positions.remove(pos)
            score += 10  # Adicionar 10 pontos quando come a pílula
            return True
    return False


# Função para verificar se o Pac-Man comeu a pílula
def check_pill():
    global score
    for pos in pill_positions:
        if pacman_position == pos:
            score += 10  # Adicionar 10 pontos quando come a pílula
            return True
    return False

# Função para verificar se Pac-Man foi capturado por um fantasma
def check_ghosts():
    return pacman_position in ghost_positions

def draw_path(path, color):
    for pos in path:
        pygame.draw.rect(screen, color, (pos[1] * CELL_SIZE, pos[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

def move_pacman_path(pos):
    if pos == None:
        return
    pacman_position[:] = pos
    pygame.draw.rect(screen, PATH_COLOR, (pos[1] * CELL_SIZE, pos[0] * CELL_SIZE, CELL_SIZE, CELL_SIZE))

# Ciclo do jogo
def game_loop():
    global score
    running = True
    clock = pygame.time.Clock()
    global path_to_draw
    #path = move_pacman_bfs()
    #path = move_pacman_dfs()
    path = move_pacman_ucs()
    path_to_draw = path.copy()
    print(path)
    while running and path != []:
        pos = path.pop()
        move_pacman_path(pos)    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        #move_pacman_reative()
        #move_pacman_models()
        

        # Mover os fantasmas depois de Pac-Man
        move_ghosts()

        # Verificar se Pac-Man comeu a pílula
        if check_pill():
            print("Pac-Man ganhou!")
            print(f'Score final: {score}')
            running = False

        # Verificar se Pac-Man foi capturado
        if check_ghosts():
            print("Pac-Man foi capturado pelos fantasmas!")
            print(f'Score final: {score}')
            running = False

        draw_game()
        clock.tick(5)  # Controla o frame rate do jogo (turn-based)

    pygame.quit()

# Iniciar o jogo
game_loop()
