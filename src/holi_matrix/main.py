#!/usr/bin/env python3
"""🎨 Holi Matrix — Colors thrown like gulal, splashing and fading."""

import curses
import random
import math
import time
import signal
import sys


HOLI_COLORS = [
    (1000, 200, 400),   # Red / Gulal
    (1000, 400, 600),   # Pink
    (1000, 200, 800),   # Magenta
    (800, 0, 600),      # Deep Magenta
    (200, 600, 200),    # Dark Green
    (0, 400, 0),        # Forest Green
    (1000, 800, 0),     # Turmeric Yellow
    (1000, 600, 0),     # Saffron Orange
    (400, 0, 1000),     # Purple
    (600, 200, 1000),   # Lavender
    (0, 800, 800),      # Teal
    (1000, 400, 400),   # Coral
]


def setup_colors():
    curses.start_color()
    curses.use_default_colors()
    pairs = []

    if curses.can_change_color():
        bg_r, bg_g, bg_b = 0, 0, 0
        for i, (r, g, b) in enumerate(HOLI_COLORS):
            for level in range(4):
                t = level / 3.0
                cr = int(r * (1 - t) + bg_r * t)
                cg = int(g * (1 - t) + bg_g * t)
                cb = int(b * (1 - t) + bg_b * t)
                cid = 20 + i * 4 + level
                pid = i * 4 + level + 1
                curses.init_color(cid, cr, cg, cb)
                # Use color as BACKGROUND with space chars for solid blocks
                curses.init_pair(pid, cid, cid)
            pairs.append(i)
    else:
        basic = [
            curses.COLOR_RED, curses.COLOR_MAGENTA, curses.COLOR_MAGENTA,
            curses.COLOR_MAGENTA, curses.COLOR_GREEN, curses.COLOR_GREEN,
            curses.COLOR_YELLOW, curses.COLOR_YELLOW, curses.COLOR_BLUE,
            curses.COLOR_CYAN, curses.COLOR_CYAN, curses.COLOR_RED,
        ]
        for i, c in enumerate(basic):
            for level in range(4):
                pid = i * 4 + level + 1
                curses.init_pair(pid, c, c)
            pairs.append(i)
    return pairs


class ColorSplash:
    """A thrown gulal — fills a solid splat outward fast, then slowly fades."""

    def __init__(self, max_y, max_x, color_idx):
        self.color_idx = color_idx
        self.cy = random.randint(3, max_y - 4)
        self.cx = random.randint(6, max_x - 7)
        self.max_y = max_y
        self.max_x = max_x

        self.max_radius = random.uniform(5, 15)
        # Irregular splat edge — wobble per 10-degree slice
        self.wobble = [random.uniform(0.6, 1.3) for _ in range(36)]

        # Phases: SPREAD (fast) -> HOLD (brief) -> FADE (slow)
        self.phase = "spread"
        self.radius = 0.0
        self.spread_speed = random.uniform(2.0, 3.5)
        self.hold_timer = 0
        self.hold_duration = random.randint(8, 16)
        self.fade_level = 0   # 0=full, 1..3=fading, 4=gone
        self.fade_timer = 0
        self.fade_speed = random.randint(5, 9)
        self.done = False

    def _edge_radius(self, angle):
        idx = int(((angle + math.pi) / (2 * math.pi)) * 36) % 36
        return self.radius * self.wobble[idx]

    def get_cells(self):
        cells = []
        fade = min(self.fade_level, 3)
        ry = int(self.max_radius) + 2
        rx = int(self.max_radius * 2) + 4

        for dy in range(-ry, ry + 1):
            for dx in range(-rx, rx + 1):
                y = self.cy + dy
                x = self.cx + dx
                if 0 <= y < self.max_y and 0 <= x < self.max_x:
                    ady = dy
                    adx = dx / 2.0
                    dist = math.sqrt(ady * ady + adx * adx)
                    angle = math.atan2(ady, adx)
                    if dist <= self._edge_radius(angle):
                        cells.append((y, x, fade))
        return cells

    def tick(self):
        if self.phase == "spread":
            self.radius += self.spread_speed
            if self.radius >= self.max_radius:
                self.radius = self.max_radius
                self.phase = "hold"
        elif self.phase == "hold":
            self.hold_timer += 1
            if self.hold_timer >= self.hold_duration:
                self.phase = "fade"
        elif self.phase == "fade":
            self.fade_timer += 1
            if self.fade_timer >= self.fade_speed:
                self.fade_timer = 0
                self.fade_level += 1
                if self.fade_level >= 4:
                    self.done = True


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(25)

    pairs = setup_colors()
    max_y, max_x = stdscr.getmaxyx()
    max_y -= 1
    max_x -= 1

    splashes = []
    frame = 0
    next_throw = 0

    while True:
        key = stdscr.getch()
        if key in (ord('q'), ord('Q'), 27):
            break

        new_y, new_x = stdscr.getmaxyx()
        if new_y - 1 != max_y or new_x - 1 != max_x:
            max_y = new_y - 1
            max_x = new_x - 1
            splashes.clear()
            stdscr.clear()

        if frame >= next_throw:
            color = random.choice(pairs)
            splashes.append(ColorSplash(max_y, max_x, color))
            next_throw = frame + random.randint(6, 14)

        stdscr.erase()

        alive = []
        for splash in splashes:
            splash.tick()
            if not splash.done:
                alive.append(splash)

        # Draw oldest first, newest on top
        for splash in alive:
            for y, x, fade in splash.get_cells():
                pair_id = splash.color_idx * 4 + fade + 1
                try:
                    # Space with background color = solid color block
                    stdscr.addstr(y, x, " ", curses.color_pair(pair_id))
                except curses.error:
                    pass

        splashes = alive
        stdscr.refresh()
        frame += 1
        time.sleep(0.03)


def run():
    signal.signal(signal.SIGINT, lambda *_: sys.exit(0))
    curses.wrapper(main)


if __name__ == "__main__":
    run()
