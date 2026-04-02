import pygame

# === CONFIGURAÇÕES ===
GRID_SIZE = 8
CELL_SIZE = 80
SCREEN_SIZE = GRID_SIZE * CELL_SIZE
QUEEN_IMAGE_PATH = 'images/queen.png'

# === CORES ===
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

pygame.init()

# ---------- Funções base (regras do problema) ----------

def attacks(q1, q2):
    """Duas rainhas atacam-se? q = (row, col)"""
    (r1, c1), (r2, c2) = q1, q2
    return (r1 == r2) or (c1 == c2) or (abs(r1 - r2) == abs(c1 - c2))

def is_valid(state, new_queen):
    """Verifica se é seguro adicionar uma nova rainha ao estado atual."""
    for queen in state:
        if attacks(queen, new_queen):
            return False
    
    return True
    # TODO 1: completar a verificação
    # Dica: usa a função attacks() para comparar com todas as rainhas em 'state'

    pass


# ---------- Classe Board (interface visual) ----------

class Board:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
        pygame.display.set_caption("Problema das 8 Rainhas (CSP)")
        try:
            img = pygame.image.load(QUEEN_IMAGE_PATH).convert_alpha()
        except Exception:
            img = pygame.Surface((CELL_SIZE - 10, CELL_SIZE - 10))
            img.fill((180, 0, 180))
        self.queen_image = pygame.transform.scale(img, (CELL_SIZE - 10, CELL_SIZE - 10))
        self.positions = []  # [(row, col), ...]

    def draw_board(self):
        self.screen.fill((0, 0, 0))
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                color = WHITE if (row + col) % 2 == 0 else GRAY
                pygame.draw.rect(self.screen, color,
                                 (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE))
        for (r, c) in self.positions:
            self.screen.blit(self.queen_image, (c * CELL_SIZE + 5, r * CELL_SIZE + 5))
        pygame.display.flip()


# ---------- Solver (CSP - Backtracking) ----------

class QueensSolver:
    def __init__(self, board):
        self.board = board

    def solve_csp(self):
        print("A resolver o problema das 8 Rainhas com CSP...")
        solution = self._backtrack(0, [])
        if solution:
            print("Solução encontrada!")
            self.board.positions = solution
        else:
            print("Nenhuma solução encontrada.")

    def _backtrack(self, row, state):
        """Procura recursiva com backtracking."""
        # TODO 2: Condição de paragem — todas as rainhas foram colocadas
        if row == GRID_SIZE:
            return state
 
        # TODO 3: Tentar colocar uma rainha em cada coluna da linha atual
        for col in range(GRID_SIZE):
            new_queen = (row, col)
            print(new_queen)

            # TODO 4: Verificar se é uma posição válida (usa is_valid)
            if is_valid(state, new_queen):
                state.append(new_queen)
                # TODO 5: Se for válida, adicionar rainha e tentar próxima linha # Dica: cria um novo estado e chama _backtrack(row + 1, new_state)
                result = self._backtrack(row + 1, state)
                if result:
                    return result

        # TODO 6: Se nenhuma coluna funcionar, faz backtrack (return None)
        state.pop()
        return None


# ---------- Loop principal ----------

def main():
    board = Board()
    solver = QueensSolver(board)
    clock = pygame.time.Clock()
    running = True

    print("Pressiona [C] para resolver com CSP (backtracking)")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    solver.solve_csp()

        board.draw_board()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
