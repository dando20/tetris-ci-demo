import pygame
import random

# Initialize pygame
pygame.init()

# Initialize sound system
# pygame.mixer.init()

# Optional background music
# Make sure tetris_music.mp3 exists in the same folder
# Uncomment these lines if you want music

# pygame.mixer.music.load("tetris_music.mp3")
# pygame.mixer.music.play(-1)

# Screen settings
SCREEN_WIDTH = 300
SCREEN_HEIGHT = 600
BLOCK_SIZE = 30

# Grid size
GRID_WIDTH = SCREEN_WIDTH // BLOCK_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // BLOCK_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)

# Create game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Beginner Tetris")

# Game clock
clock = pygame.time.Clock()

# Tetromino shapes
SHAPES = [
    [[1, 1, 1, 1]],

    [[1, 1],
     [1, 1]],

    [[0, 1, 0],
     [1, 1, 1]],

    [[1, 1, 0],
     [0, 1, 1]],

    [[0, 1, 1],
     [1, 1, 0]],

    [[1, 0, 0],
     [1, 1, 1]],

    [[0, 0, 1],
     [1, 1, 1]]
]

# Piece colors
SHAPE_COLORS = [
    CYAN,
    YELLOW,
    PURPLE,
    GREEN,
    RED,
    BLUE,
    ORANGE
]

# Empty game board
board = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

# score system

score = 0

# Piece class
class Piece:
    def __init__(self):
        self.shape = random.choice(SHAPES)
        self.color = SHAPE_COLORS[SHAPES.index(self.shape)]
        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]

# Create first piece
current_piece = Piece()

# Collision detection
def collision(piece, dx=0, dy=0):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):

            if cell:
                new_x = piece.x + x + dx
                new_y = piece.y + y + dy

                # Wall collision
                if new_x < 0 or new_x >= GRID_WIDTH:
                    return True

                # Floor collision
                if new_y >= GRID_HEIGHT:
                    return True

                # Block collision
                if new_y >= 0 and board[new_y][new_x] != BLACK:
                    return True

    return False

# Merge piece into board
def merge_piece(piece):
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):

            if cell:
                board[piece.y + y][piece.x + x] = piece.color

# Clear completed lines
def clear_lines():
    global board
    global score   #IMPORTANT FOR SCORE


    new_board = [row for row in board if BLACK in row]

    cleared_lines = GRID_HEIGHT - len(new_board)

    score += cleared_lines * 100    # new line added for score

    for _ in range(cleared_lines):
        new_board.insert(0, [BLACK for _ in range(GRID_WIDTH)])

    board = new_board

# Draw everything
def draw_board():
    screen.fill(BLACK)

    # Draw placed blocks
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):

            pygame.draw.rect(
                screen,
                board[y][x],
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            )

            pygame.draw.rect(
                screen,
                WHITE,
                (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE),
                1
            )

    # Draw current falling piece
    for y, row in enumerate(current_piece.shape):
        for x, cell in enumerate(row):

            if cell:
                pygame.draw.rect(
                    screen,
                    current_piece.color,
                    (
                        (current_piece.x + x) * BLOCK_SIZE,
                        (current_piece.y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    )
                )

                pygame.draw.rect(
                    screen,
                    WHITE,
                    (
                        (current_piece.x + x) * BLOCK_SIZE,
                        (current_piece.y + y) * BLOCK_SIZE,
                        BLOCK_SIZE,
                        BLOCK_SIZE
                    ),
                    1
                )

    # for scoring
    font = pygame.font.SysFont(None, 30)
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

# Game loop
running = True
fall_time = 0
fall_speed = 500

while running:

    dt = clock.tick(60)
    fall_time += dt

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Move left
            if event.key == pygame.K_LEFT:
                if not collision(current_piece, dx=-1):
                    current_piece.x -= 1

            # Move right
            if event.key == pygame.K_RIGHT:
                if not collision(current_piece, dx=1):
                    current_piece.x += 1

            # Move down
            if event.key == pygame.K_DOWN:
                if not collision(current_piece, dy=1):
                    current_piece.y += 1

            # Rotate
            if event.key == pygame.K_UP:

                old_shape = current_piece.shape

                current_piece.rotate()

                if collision(current_piece):
                    current_piece.shape = old_shape

    # Automatic falling
    if fall_time > fall_speed:

        fall_time = 0

        if not collision(current_piece, dy=1):
            current_piece.y += 1

        else:
            merge_piece(current_piece)
            clear_lines()

            current_piece = Piece()

            # Game over
            if collision(current_piece):
                print("Game Over")
                running = False

    # Draw game
    draw_board()

    pygame.display.update()

# Quit pygame
pygame.quit()
