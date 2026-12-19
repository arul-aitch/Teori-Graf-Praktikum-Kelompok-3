"""Pencarian rute Knight's Tour menggunakan Warnsdorff's Rule (bagian Person 2)."""

import random

from board_logic import (
    BOARD_SIZE,
    TOTAL_SQUARES,
    format_square,
    get_valid_moves,
    is_inside,
    is_knight_move,
)


def count_onward_moves(pos, visited):
    """Mengembalikan jumlah langkah legal lanjutan yang belum dikunjungi dari pos."""
    return len(get_valid_moves(pos, visited))

def pick_next_move(pos, visited):
    """Memilih langkah berikutnya dengan derajat terkecil (acak saat seri), atau None."""
    candidates = get_valid_moves(pos, visited)

    if not candidates:
        return None

    scored = [(c, count_onward_moves(c, visited)) for c in candidates]
    minimum_degree = min(deg for _, deg in scored)
    tied_moves = [c for c, deg in scored if deg == minimum_degree]

    return random.choice(tied_moves)

def build_tour_attempt(start):
    """TODO: Jalankan 1 percobaan rute 64 kotak dari start, kembalikan list path atau None."""
    visited = [[False for _ in range (BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    path = []
    current = start

    if not is_inside(current[0], current[1]):
        return None;

    while len(path) < TOTAL_SQUARES:
        path.append(current)
        visited[current[0]][current[1]] = True

        if len(path) == TOTAL_SQUARES:
            break

        next_move = pick_next_move(current, visited)

        if next_move is None:
            return None

        current = next_move
    return path



def validate_tour(path, closed):
    """ Validasi rute open atau closed tour """
    if path is None:
        return False, "Rute tidak ditemukan."

    if len(path) != TOTAL_SQUARES:
        return False, f"Rute hanya memiliki {len(path)} kotak."

    if len(set(path)) != TOTAL_SQUARES:
        return False, "Rute mengunjungi kotak yang sama lebih dari sekali."

    for pos in path:
        if not is_inside(pos[0], pos[1]):
            return False, "Rute melewati kotak di luar papan."

    for pos_a, pos_b in zip(path, path[1:]):
        if not is_knight_move(pos_a, pos_b):
            return (
                False,
                f"Langkah {format_square(pos_a)} -> "
                f"{format_square(pos_b)} tidak sah."
            )

    if closed:
        if not is_knight_move(path[-1], path[0]):
            return False, "Closed tour tidak kembali ke kotak awal"
        return True, "Closed tour valid"
    if is_knight_move(path[-1], path[0]):
        return False, "Open tour tidak boleh menyerang kotak awal"
    return True, "Open tour valid"


def solve_tour(start, closed=False, max_attempts=5000):
    """Mengulang percobaan pencarian hingga rute valid"""
    if not is_inside(start[0], start[1]):
        return None, 0

    for attempt in range(1, max_attempts + 1):
        path = build_tour_attempt(start)
        is_valid, _ = validate_tour(path, closed)

        if is_valid:
            return path, attempt

    return None, max_attempts