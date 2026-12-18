"""Antarmuka GUI Knight's Tour 8x8 menggunakan Tkinter."""

import os
import tkinter as tk

from board_logic import BOARD_SIZE, TOTAL_SQUARES, format_square, parse_square
from solver import solve_tour, validate_tour

CELL = 58
MARGIN = 26
CANVAS_SIZE = MARGIN * 2 + BOARD_SIZE * CELL

COLOR_LIGHT = "#F8FAFC"
COLOR_DARK = "#D9E2EC"
COLOR_VISITED_LIGHT = "#DBEAFE"
COLOR_VISITED_DARK = "#BFDBFE"
COLOR_START = "#86EFAC"
COLOR_CURRENT = "#FDE68A"
COLOR_LINE = "#1E293B"
COLOR_CLOSED = "#DC2626"
COLOR_TEXT = "#0F172A"
COLOR_BORDER = "#94A3B8"


class BoardView(tk.Canvas):
    def __init__(self, master, on_select=None):
        super().__init__(
            master,
            width=CANVAS_SIZE,
            height=CANVAS_SIZE,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self._on_select = on_select
        self._knight_img = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "knight.png"))
        self.bind("<Button-1>", self._handle_click)

    def _square_center(self, pos):
        row, col = pos
        return MARGIN + col * CELL + CELL / 2, MARGIN + row * CELL + CELL / 2

    def _pixel_to_square(self, x, y):
        col = int((x - MARGIN) // CELL)
        row = int((y - MARGIN) // CELL)
        if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
            return row, col
        return None

    def _handle_click(self, event):
        if self._on_select is None:
            return
        pos = self._pixel_to_square(event.x, event.y)
        if pos is not None:
            self._on_select(pos)

    def _pick_fill(self, pos, visited_set, start_pos, current_pos):
        if pos == current_pos:
            return COLOR_CURRENT
        if pos == start_pos:
            return COLOR_START
        is_light = (pos[0] + pos[1]) % 2 == 0
        if pos in visited_set:
            return COLOR_VISITED_LIGHT if is_light else COLOR_VISITED_DARK
        return COLOR_LIGHT if is_light else COLOR_DARK

    def _draw_grid(self, visited_set, start_pos, current_pos):
        for row in range(BOARD_SIZE):
            rank_y = MARGIN + row * CELL + CELL / 2
            self.create_text(MARGIN / 2, rank_y, text=str(BOARD_SIZE - row), font=("TkDefaultFont", 10, "bold"), fill="#475569")
            for col in range(BOARD_SIZE):
                x1, y1 = MARGIN + col * CELL, MARGIN + row * CELL
                fill = self._pick_fill((row, col), visited_set, start_pos, current_pos)
                self.create_rectangle(x1, y1, x1 + CELL, y1 + CELL, fill=fill, outline=COLOR_BORDER, width=1)

        for col in range(BOARD_SIZE):
            file_x = MARGIN + col * CELL + CELL / 2
            label = chr(ord("A") + col)
            self.create_text(file_x, CANVAS_SIZE - MARGIN / 2, text=label, font=("TkDefaultFont", 10, "bold"), fill="#475569")
            self.create_text(file_x, MARGIN / 2, text=label, font=("TkDefaultFont", 10, "bold"), fill="#475569")

    def draw_empty(self, start_pos=None):
        self.delete("all")
        self._draw_grid(set(), start_pos, None)
        if start_pos is not None:
            cx, cy = self._square_center(start_pos)
            self.create_image(cx, cy, image=self._knight_img)

    def draw_tour(self, path, step_count, closed=False):
        self.delete("all")
        visible = path[:step_count]
        if not visible:
            self.draw_empty()
            return

        start_pos = visible[0]
        current_pos = visible[-1]
        self._draw_grid(set(visible), start_pos, current_pos)

        centers = [self._square_center(pos) for pos in visible]
        for i in range(len(centers) - 1):
            x1, y1 = centers[i]
            x2, y2 = centers[i + 1]
            arrow = tk.LAST if i == len(centers) - 2 else tk.NONE
            self.create_line(x1, y1, x2, y2, fill=COLOR_LINE, width=2, arrow=arrow, arrowshape=(9, 11, 4))

        if closed and step_count == TOTAL_SQUARES:
            x1, y1 = centers[-1]
            x2, y2 = centers[0]
            self.create_line(x1, y1, x2, y2, fill=COLOR_CLOSED, width=2, dash=(5, 4), arrow=tk.LAST, arrowshape=(9, 11, 4))

        sx, sy = centers[0]
        self.create_oval(sx - 5, sy - 5, sx + 5, sy + 5, fill="#15803D", outline="#FFFFFF", width=1)

        kx, ky = centers[-1]
        self.create_image(kx + 3, ky + 4, image=self._knight_img)

        for idx, (row, col) in enumerate(visible, start=1):
            tx = MARGIN + col * CELL + 11
            ty = MARGIN + row * CELL + 10
            self.create_text(tx, ty, text=str(idx), font=("TkDefaultFont", 8, "bold"), fill=COLOR_TEXT)


class KnightsTourApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Knight's Tour 8x8 — Kelompok 3")
        self.root.resizable(False, False)

        self._after_id = None
        self._path = []
        self._closed = False

        self.start_var = tk.StringVar(value="D4")
        self.closed_var = tk.BooleanVar(value=False)
        self.status_var = tk.StringVar(value="Pilih kotak awal (klik papan atau ketik A1-H8).")

        self._build_layout()
        self.board.draw_empty(parse_square(self.start_var.get()))

    def _build_layout(self):
        container = tk.Frame(self.root, padx=12, pady=12, bg="#F8FAFC")
        container.pack(fill=tk.BOTH, expand=True)

        self.board = BoardView(container, on_select=self._on_board_click)
        self.board.pack(side=tk.LEFT, padx=(0, 12))

        panel = tk.Frame(container, width=260, bg="#F8FAFC")
        panel.pack(side=tk.RIGHT, fill=tk.Y)
        panel.pack_propagate(False)

        tk.Label(panel, text="Posisi Awal Kuda (A1-H8):", bg="#F8FAFC", anchor="w", font=("TkDefaultFont", 10, "bold")).pack(fill=tk.X)
        entry = tk.Entry(panel, textvariable=self.start_var, font=("TkDefaultFont", 11))
        entry.pack(fill=tk.X, pady=(4, 2))
        entry.bind("<Return>", lambda _e: self.run_tour(animate=False))
        tk.Label(panel, text="Klik papan atau ketik lalu tekan Enter", bg="#F8FAFC", fg="#64748B", anchor="w", font=("TkDefaultFont", 8)).pack(fill=tk.X, pady=(0, 8))

        tk.Label(panel, text="Jenis Tour:", bg="#F8FAFC", anchor="w", font=("TkDefaultFont", 10, "bold")).pack(fill=tk.X)
        tk.Radiobutton(panel, text="Open Tour (bebas di akhir)", variable=self.closed_var, value=False, bg="#F8FAFC", anchor="w").pack(fill=tk.X)
        tk.Radiobutton(panel, text="Closed Tour (menyerang awal)", variable=self.closed_var, value=True, bg="#F8FAFC", anchor="w").pack(fill=tk.X, pady=(0, 8))

        tk.Button(panel, text="Tampilkan Langsung", command=lambda: self.run_tour(animate=False), bg="#2563EB", fg="#FFFFFF").pack(fill=tk.X, pady=2)
        tk.Button(panel, text="Animasi Langkah", command=lambda: self.run_tour(animate=True), bg="#0F766E", fg="#FFFFFF").pack(fill=tk.X, pady=2)
        tk.Button(panel, text="Reset", command=self.reset).pack(fill=tk.X, pady=(2, 8))

        self.status_label = tk.Label(panel, textvariable=self.status_var, bg="#F8FAFC", fg="#0F172A", wraplength=250, justify=tk.LEFT, anchor="w")
        self.status_label.pack(fill=tk.X, pady=(0, 8))

        tk.Label(panel, text="Urutan Rute (1-64):", bg="#F8FAFC", anchor="w", font=("TkDefaultFont", 10, "bold")).pack(fill=tk.X)
        text_frame = tk.Frame(panel)
        text_frame.pack(fill=tk.BOTH, expand=True, pady=(4, 0))
        scroll = tk.Scrollbar(text_frame)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.route_text = tk.Text(text_frame, wrap=tk.WORD, yscrollcommand=scroll.set, font=("Courier", 9), state=tk.DISABLED)
        self.route_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.config(command=self.route_text.yview)

    def _cancel_animation(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None

    def _set_route_text(self, text):
        self.route_text.config(state=tk.NORMAL)
        self.route_text.delete("1.0", tk.END)
        self.route_text.insert(tk.END, text)
        self.route_text.config(state=tk.DISABLED)

    def _on_board_click(self, pos):
        self._cancel_animation()
        self.start_var.set(format_square(pos))
        self.board.draw_empty(pos)
        self.status_label.config(fg="#0F172A")
        self.status_var.set(f"Kotak awal dipilih: {format_square(pos)}.")

    def run_tour(self, animate=False):
        self._cancel_animation()
        start = parse_square(self.start_var.get())
        if start is None:
            self.status_label.config(fg="#DC2626")
            self.status_var.set("Format kotak tidak valid. Gunakan A1 sampai H8.")
            return

        self._closed = self.closed_var.get()
        try:
            path, attempts = solve_tour(start, closed=self._closed)
            if path is None:
                self.status_label.config(fg="#DC2626")
                self.status_var.set("Rute tidak ditemukan dalam batas percobaan.")
                return

            self._path = path
            _, message = validate_tour(path, self._closed)
        except NotImplementedError:
            self.status_label.config(fg="#DC2626")
            self.status_var.set("Fungsi pada solver.py belum diimplementasikan.")
            return

        self.status_label.config(fg="#15803D")
        self.status_var.set(f"{message} (percobaan ke-{attempts}).")
        self._set_route_text(" -> ".join(format_square(p) for p in path))

        if animate:
            self._animate_step(1)
        else:
            self.board.draw_tour(path, len(path), closed=self._closed)

    def _animate_step(self, step):
        self.board.draw_tour(self._path, step, closed=self._closed)
        if step < len(self._path):
            self._after_id = self.root.after(45, self._animate_step, step + 1)
        else:
            self._after_id = None

    def reset(self):
        self._cancel_animation()
        self._path = []
        self._set_route_text("")
        start = parse_square(self.start_var.get())
        self.board.draw_empty(start)
        self.status_label.config(fg="#0F172A")
        self.status_var.set("Papan direset. Siap memilih kotak awal.")


def main():
    root = tk.Tk()
    KnightsTourApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
