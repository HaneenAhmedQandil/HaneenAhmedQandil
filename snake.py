"""Draws a snake that eats my GitHub contributions, from the calendar on my public profile.

Usage: python3 snake.py <github user> <output folder>
"""
import re
import sys
import time
import urllib.request
from collections import deque
from pathlib import Path

CELL, DOT = 16, 12  # distance between squares, and size of a square
STEP = 0.09  # seconds the snake needs for one square
SIZES = [14, 12, 10, 9]  # head to tail

# File name: snake colour, then the squares from no contributions to the most.
THEMES = {
    'snake.svg': ('#155dfc', ['#eef2ff', '#c6d2ff', '#7c86ff', '#4f39f6', '#312c85']),
    'snake-dark.svg': ('#51a2ff', ['#161b22', '#312c85', '#4f39f6', '#7c86ff', '#c6d2ff']),
}


def read_calendar(user):
    """Returns {(column, row): level 0 to 4}."""
    request = urllib.request.Request(
        f'https://github.com/users/{user}/contributions', headers={'User-Agent': 'contribution-snake'}
    )
    for attempt in range(3):
        try:
            page = urllib.request.urlopen(request, timeout=20).read().decode()
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5)
    grid = {}
    for tag in re.findall(r'<td[^>]*data-date=[^>]*>', page):
        row, column = re.search(r'contribution-day-component-(\d+)-(\d+)', tag).groups()
        grid[int(column), int(row)] = int(re.search(r'data-level="(\d)"', tag)[1])
    if len(grid) < 300:
        sys.exit('Could not read the contribution calendar; keeping the old pictures.')
    return grid


def find_path(start, goals, body, columns):
    """Shortest way to the nearest goal that doesn't cross the snake's own body."""
    queue, came_from = deque([start]), {start: None}
    while queue:
        here = queue.popleft()
        if here in goals:
            path = []
            while here != start:
                path.append(here)
                here = came_from[here]
            return path[::-1]
        x, y = here
        for there in ((x + 1, y), (x, y + 1), (x, y - 1), (x - 1, y)):
            inside = -1 <= there[0] <= columns and -1 <= there[1] <= 7
            if inside and there not in came_from and there not in body:
                came_from[there] = here
                queue.append(there)
    sys.exit('The snake is stuck.')


def plan(grid):
    """Returns the closed loop the snake follows, and when it eats each square."""
    columns = max(column for column, _ in grid) + 1
    left = {cell for cell, level in grid.items() if level}
    home = [(x, -1) for x in range(len(SIZES))]
    loop, eaten = list(home), {}
    while left:
        for cell in find_path(loop[-1], left, loop[-len(SIZES):-1], columns):
            loop.append(cell)
            if cell in left:
                left.remove(cell)
                eaten[cell] = len(loop) - 1
    # Back to the start from below, so the animation repeats without a jump or a sudden turn.
    corner = (-1, -1)
    loop += find_path(loop[-1], {(-1, 0)}, loop[-len(SIZES):-1] + home + [corner], columns)
    loop.append(corner)
    return loop, eaten, columns


def draw(grid, loop, eaten, columns, snake, dots):
    steps = len(loop)
    percent = lambda step: f'{100 * step / steps:.3f}%'
    css, shapes = [], []

    for (x, y), level in sorted(grid.items()):
        name = ''
        if level:
            name = f' class="d" style="animation-name:d{x}-{y}"'
            at = eaten[x, y]
            css.append(
                f'@keyframes d{x}-{y}{{0%,{percent(at)}{{fill:{dots[level]}}}'
                f'{percent(at + 0.5)},100%{{fill:{dots[0]}}}}}'
            )
        shapes.append(
            f'<rect x="{x * CELL + 2}" y="{y * CELL + 2}" width="{DOT}" height="{DOT}" rx="2" fill="{dots[level]}"{name}/>'
        )

    for part, size in enumerate(SIZES):
        spots = [loop[(step - part) % steps] for step in range(steps + 1)]
        frames = []
        for step, (x, y) in enumerate(spots):
            if 0 < step < steps:
                (ax, ay), (bx, by) = spots[step - 1], spots[step + 1]
                if (x - ax, y - ay) == (bx - x, by - y):
                    continue  # still going straight
            frames.append(f'{percent(step)}{{transform:translate({x * CELL}px,{y * CELL}px)}}')
        css.append(f'@keyframes s{part}{{{"".join(frames)}}}')
        gap = (CELL - size) / 2
        x, y = spots[0]
        shapes.append(
            f'<rect class="s" x="{gap}" y="{gap}" width="{size}" height="{size}" rx="{size / 3:.1f}" '
            f'style="transform:translate({x * CELL}px,{y * CELL}px);animation-name:s{part}"/>'
        )

    width, height = (columns + 2) * CELL, 9 * CELL
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-CELL} {-CELL} {width} {height}" width="{width}" height="{height}">'
        f'<style>.d,.s{{animation:x {steps * STEP:.2f}s linear infinite}}.s{{fill:{snake}}}'
        f'@media (prefers-reduced-motion:reduce){{.d,.s{{animation:none!important}}}}'
        f'{"".join(css)}</style>{"".join(shapes)}</svg>'
    )


def main():
    user, folder = sys.argv[1], Path(sys.argv[2])
    grid = read_calendar(user)
    loop, eaten, columns = plan(grid)
    folder.mkdir(parents=True, exist_ok=True)
    for name, (snake, dots) in THEMES.items():
        (folder / name).write_text(draw(grid, loop, eaten, columns, snake, dots))
    print(f'{len(eaten)} squares eaten in {len(loop)} steps')


main()
