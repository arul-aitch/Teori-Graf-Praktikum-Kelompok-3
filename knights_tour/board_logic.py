"""Aturan papan catur 8x8, konversi koordinat, dan langkah sah kuda."""

BOARD_SIZE = 8
TOTAL_SQUARES = BOARD_SIZE * BOARD_SIZE
KNIGHT_MOVES = (
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1),
)


def is_inside(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def is_knight_move(pos_a, pos_b):
    return (abs(pos_a[0] - pos_b[0]), abs(pos_a[1] - pos_b[1])) in ((2, 1), (1, 2))


def parse_square(text):
    cleaned = text.strip().upper()
    if len(cleaned) != 2 or cleaned[0] not in "ABCDEFGH" or cleaned[1] not in "12345678":
        return None
    return BOARD_SIZE - int(cleaned[1]), ord(cleaned[0]) - ord("A")


def format_square(pos):
    row, col = pos
    return f"{chr(ord('A') + col)}{BOARD_SIZE - row}"


def get_valid_moves(pos, visited):
    row, col = pos
    return [
        (row + dr, col + dc)
        for dr, dc in KNIGHT_MOVES
        if is_inside(row + dr, col + dc) and not visited[row + dr][col + dc]
    ]
