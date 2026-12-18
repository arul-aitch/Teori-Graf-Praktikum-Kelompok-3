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
    """TODO: Kembalikan jumlah langkah legal lanjutan yang belum dikunjungi dari pos."""
    raise NotImplementedError("count_onward_moves belum diimplementasikan")


def pick_next_move(pos, visited):
    """TODO: Pilih langkah berikutnya dengan derajat terkecil (acak saat seri), atau None."""
    raise NotImplementedError("pick_next_move belum diimplementasikan")


def build_tour_attempt(start):
    """TODO: Jalankan 1 percobaan rute 64 kotak dari start, kembalikan list path atau None."""
    raise NotImplementedError("build_tour_attempt belum diimplementasikan")


def validate_tour(path, closed):
    """TODO: Kembalikan (is_valid, pesan) untuk rute 64 kotak unik, langkah sah, dan mode open/closed."""
    raise NotImplementedError("validate_tour belum diimplementasikan")


def solve_tour(start, closed=False, max_attempts=5000):
    """TODO: Ulangi pencarian hingga valid, kembalikan (path, jumlah_percobaan) atau (None, max_attempts)."""
    raise NotImplementedError("solve_tour belum diimplementasikan")
