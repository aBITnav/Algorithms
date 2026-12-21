#!/usr/bin/env python3
# Copyright (c) 2018-2026 eAbhiSoft — Abhinav Jha (aBITnav)
# Licensed under the eAbhiSoft Public License v1.0 (EASL-1.0)
# SPDX-License-Identifier: LicenseRef-EASL-1.0
# https://eabhisoft.github.io/eAbhiSoft/license.html

"""
Generate crisp, dark-mode animated GIF walkthroughs for all 17 algorithms.
Uses 2x supersampling + macOS/system TrueType fonts via Pillow.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 2x supersampled canvas -> downsampled to 820x470 for anti-aliased crispness
W, H = 1640, 940
OUT_W, OUT_H = 820, 470

# GitHub Dark + Vibrant Semantic Palette
BG = "#0d1117"
SURFACE = "#161b22"
SURFACE2 = "#1f2630"
BORDER = "#30363d"
TEXT = "#f0f6fc"
MUTED = "#8b949e"
BLUE = "#58a6ff"
BLUE_BG = "#13233a"
GREEN = "#3fb950"
GREEN_BG = "#122d1d"
AMBER = "#f0883e"
AMBER_BG = "#332110"
PURPLE = "#bc8cff"
PURPLE_BG = "#261b3a"
RED = "#f85149"
RED_BG = "#341417"
CYAN = "#39c5cf"
CYAN_BG = "#102d32"


def load_font(size, bold=False, mono=False):
    candidates = []
    if mono:
        candidates = [
            "/System/Library/Fonts/SFNSMono.ttf",
            "/System/Library/Fonts/Menlo.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        ]
    elif bold:
        candidates = [
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
            "/System/Library/Fonts/SFNS.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
    else:
        candidates = [
            "/System/Library/Fonts/SFNS.ttf",
            "/System/Library/Fonts/Helvetica.ttc",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


F_TITLE = load_font(44, bold=True)
F_SUB = load_font(26, bold=False)
F_BADGE = load_font(24, bold=True)
F_HEAD = load_font(28, bold=True)
F_BODY = load_font(26, bold=False)
F_SMALL = load_font(22, bold=False)
F_MONO = load_font(26, mono=True)
F_MONO_LG = load_font(32, mono=True)
F_MONO_SM = load_font(21, mono=True)


def text_size(draw, txt, font):
    bbox = draw.textbbox((0, 0), txt, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def draw_centered_text(draw, cx, cy, txt, font, fill=TEXT):
    l, t, r, b = draw.textbbox((0, 0), txt, font=font)
    tw, th = r - l, b - t
    draw.text((cx - tw / 2 - l, cy - th / 2 - t), txt, font=font, fill=fill)


def draw_pill(draw, x, y, txt, font, bg, fg, border=None, pad_x=22, pad_y=10):
    tw, th = text_size(draw, txt, font)
    rw, rh = tw + pad_x * 2, th + pad_y * 2
    draw.rounded_rectangle([x, y, x + rw, y + rh], radius=rh // 2, fill=bg, outline=border or fg, width=2)
    draw_centered_text(draw, x + rw / 2, y + rh / 2, txt, font, fg)
    return rw, rh


def draw_box(draw, x, y, w, h, txt, sub=None, bg=SURFACE2, border=BORDER, fg=TEXT, font=F_MONO_LG, radius=14, width=3):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=bg, outline=border, width=width)
    if sub is not None:
        draw_centered_text(draw, x + w / 2, y + h * 0.42, str(txt), font, fg)
        draw_centered_text(draw, x + w / 2, y + h * 0.78, str(sub), F_MONO_SM, MUTED)
    else:
        draw_centered_text(draw, x + w / 2, y + h / 2, str(txt), font, fg)


def draw_circle_node(draw, cx, cy, r, txt, bg=SURFACE2, border=BORDER, fg=TEXT, font=F_MONO_LG, width=4, badge=None, badge_color=AMBER):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg, outline=border, width=width)
    draw_centered_text(draw, cx, cy, str(txt), font, fg)
    if badge is not None:
        bw, bh = text_size(draw, str(badge), F_MONO_SM)
        px, py = cx + r * 0.62, cy - r * 0.85
        draw.rounded_rectangle([px - bw / 2 - 10, py - bh / 2 - 5, px + bw / 2 + 10, py + bh / 2 + 5],
                               radius=12, fill=BG, outline=badge_color, width=2)
        draw_centered_text(draw, px, py, str(badge), F_MONO_SM, badge_color)


def draw_arrow(draw, x1, y1, x2, y2, color=MUTED, width=4, shrink1=0, shrink2=0, label=None, label_offset=(0, -22), label_color=None):
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    ux, uy = dx / dist, dy / dist
    sx, sy = x1 + ux * shrink1, y1 + uy * shrink1
    ex, ey = x2 - ux * shrink2, y2 - uy * shrink2
    draw.line([sx, sy, ex, ey], fill=color, width=width)
    # Arrowhead
    ah = 18
    aw = 9
    px, py = -uy, ux
    p1 = (ex, ey)
    p2 = (ex - ux * ah + px * aw, ey - uy * ah + py * aw)
    p3 = (ex - ux * ah - px * aw, ey - uy * ah - py * aw)
    draw.polygon([p1, p2, p3], fill=color)
    if label is not None:
        mx, my = (sx + ex) / 2 + label_offset[0], (sy + ey) / 2 + label_offset[1]
        tw, th = text_size(draw, str(label), F_MONO_SM)
        draw.rounded_rectangle([mx - tw / 2 - 8, my - th / 2 - 4, mx + tw / 2 + 8, my + th / 2 + 4],
                               radius=8, fill=BG, outline=color, width=2)
        draw_centered_text(draw, mx, my, str(label), F_MONO_SM, label_color or color)


def draw_curved_arrow(draw, x1, y1, x2, y2, lift=-70, color=PURPLE, width=4, label=None):
    pts = []
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + lift
    steps = 28
    for i in range(steps + 1):
        t = i / steps
        x = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t ** 2 * x2
        y = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t ** 2 * y2
        pts.append((x, y))
    draw.line(pts, fill=color, width=width)
    # Arrowhead along final tangent
    dx, dy = pts[-1][0] - pts[-3][0], pts[-1][1] - pts[-3][1]
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    px, py = -uy, ux
    ex, ey = pts[-1]
    draw.polygon([(ex, ey), (ex - ux * 18 + px * 9, ey - uy * 18 + py * 9),
                  (ex - ux * 18 - px * 9, ey - uy * 18 - py * 9)], fill=color)
    if label:
        mx, my = pts[steps // 2]
        tw, th = text_size(draw, label, F_MONO_SM)
        draw.rounded_rectangle([mx - tw / 2 - 10, my - th / 2 - 6, mx + tw / 2 + 10, my + th / 2 + 6],
                               radius=10, fill=BG, outline=color, width=2)
        draw_centered_text(draw, mx, my, label, F_MONO_SM, color)


def make_frame(title, category, complexity, step_idx, total_steps, caption, formula=""):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Outer subtle border card
    draw.rounded_rectangle([24, 24, W - 24, H - 24], radius=24, fill=SURFACE, outline=BORDER, width=3)

    # Header
    draw.text((64, 48), title, font=F_TITLE, fill=TEXT)
    cw, _ = text_size(draw, complexity, F_BADGE)
    draw_pill(draw, W - 64 - cw - 44, 52, complexity, F_BADGE, PURPLE_BG, PURPLE)
    catw, _ = text_size(draw, category, F_BADGE)
    draw_pill(draw, W - 64 - cw - 44 - catw - 64, 52, category, F_BADGE, BLUE_BG, BLUE)

    # Header divider
    draw.line([48, 122, W - 48, 122], fill=BORDER, width=2)

    # Main stage background
    draw.rounded_rectangle([48, 142, W - 48, 742], radius=18, fill=BG, outline=BORDER, width=2)

    # Footer narration panel
    draw.rounded_rectangle([48, 760, W - 48, 892], radius=18, fill=SURFACE2, outline=BORDER, width=2)
    step_txt = f"Step {step_idx}/{total_steps}"
    sw, _ = draw_pill(draw, 72, 782, step_txt, F_BADGE, GREEN_BG if step_idx == total_steps else BLUE_BG,
                      GREEN if step_idx == total_steps else BLUE)
    draw.text((72 + sw + 24, 788), caption, font=F_BODY, fill=TEXT)
    if formula:
        draw.text((72, 838), formula, font=F_MONO_SM, fill=CYAN)

    # Progress bar along bottom of footer
    bar_x1, bar_x2, bar_y = 72, W - 72, 876
    draw.rounded_rectangle([bar_x1, bar_y, bar_x2, bar_y + 8], radius=4, fill=BORDER)
    prog = int(bar_x1 + (bar_x2 - bar_x1) * (step_idx / max(total_steps, 1)))
    draw.rounded_rectangle([bar_x1, bar_y, prog, bar_y + 8], radius=4,
                           fill=GREEN if step_idx == total_steps else BLUE)
    return img, draw


def save_gif(rel_path, frames, durations):
    out_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    small = [f.resize((OUT_W, OUT_H), Image.Resampling.LANCZOS).convert("P", palette=Image.Palette.ADAPTIVE, colors=256)
             for f in frames]
    small[0].save(
        out_path,
        save_all=True,
        append_images=small[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    kb = os.path.getsize(out_path) / 1024
    print(f"Generated {rel_path} ({len(frames)} frames, {kb:.1f} KB)")


# ---------------------------------------------------------------------------
# 1. 1D Fenwick Tree (BIT)
# ---------------------------------------------------------------------------
def gen_bit_1d():
    arr = [0, 3, 2, -1, 6, 5, 4, -3, 3]
    bit = [0] * 9
    for i in range(1, 9):
        bit[i] = sum(arr[i - (i & -i) + 1: i + 1])

    steps = [
        ("intro", [], 0, "Each BIT[i] stores the sum of a range of length lowbit(i) = i & -i", "Array A[1..8] = [3, 2, -1, 6, 5, 4, -3, 3]"),
        ("q", [7], 4, "Query prefix_sum(7): start at index 7 (binary 111), add BIT[7] = -3", "sum = 0 + BIT[7] = -3  |  next: 7 - (7 & -7) = 6"),
        ("q", [7, 6], 6, "Jump to index 6 (binary 110), add BIT[6] = 9 (covers indices 5..6)", "sum = -3 + BIT[6](9) = 6  |  next: 6 - (6 & -6) = 4"),
        ("q", [7, 6, 4], 16, "Jump to index 4 (binary 100), add BIT[4] = 10 (covers indices 1..4)", "sum = 6 + BIT[4](10) = 16  |  next: 4 - 4 = 0 (done!)"),
        ("u", [3], 0, "Update update(idx=3, +5): add +5 to BIT[3] (binary 011)", "BIT[3]: -1 -> 4  |  next: 3 + (3 & -3) = 4"),
        ("u", [3, 4], 0, "Propagate upward to index 4 (binary 100): add +5 to BIT[4]", "BIT[4]: 10 -> 15  |  next: 4 + (4 & -4) = 8"),
        ("u", [3, 4, 8], 0, "Propagate to index 8 (binary 1000): add +5 to BIT[8]. Update complete!", "BIT[8]: 19 -> 24  |  Only 3 cells touched in O(log N)!"),
    ]
    frames, durs = [], []
    for idx, (mode, active, running, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Fenwick Tree (1D BIT)", "Data Structure", "O(log N)", idx, len(steps), cap, form)
        cur_bit = list(bit)
        if mode == "u":
            for u_i in active:
                cur_bit[u_i] += 5
        # Draw array A[1..8]
        draw.text((90, 175), "Original Array A[1..8]:", font=F_HEAD, fill=MUTED)
        bw, bh = 152, 84
        sx = 175
        for i in range(1, 9):
            x = sx + (i - 1) * (bw + 12)
            val = arr[i] + (5 if mode == "u" and i == 3 else 0)
            hi = (mode == "u" and i == 3)
            draw_box(draw, x, 220, bw, bh, val, f"i={i} ({i:04b})",
                     bg=AMBER_BG if hi else SURFACE2, border=AMBER if hi else BORDER, fg=AMBER if hi else TEXT)

        # Draw BIT[1..8] with responsibility bars
        draw.text((90, 345), "Fenwick Array BIT[1..8]  (with covered ranges):", font=F_HEAD, fill=MUTED)
        for i in range(1, 9):
            x = sx + (i - 1) * (bw + 12)
            is_act = i in active
            is_cur = active and i == active[-1]
            col = AMBER if (mode == "u" and is_cur) else (GREEN if is_cur else (BLUE if is_act else BORDER))
            bg = AMBER_BG if (mode == "u" and is_cur) else (GREEN_BG if is_cur else (BLUE_BG if is_act else SURFACE2))
            draw_box(draw, x, 392, bw, 94, cur_bit[i], f"lowbit={i & -i}", bg=bg, border=col, fg=col if is_act else TEXT)

            # Responsibility bar underneath
            span = i & -i
            start_i = i - span + 1
            bx1 = sx + (start_i - 1) * (bw + 12) + 8
            bx2 = x + bw - 8
            bar_y = 512 + (span.bit_length() - 1) * 34
            draw.rounded_rectangle([bx1, bar_y, bx2, bar_y + 22], radius=8,
                                   fill=col if is_act else SURFACE2, outline=col if is_act else BORDER, width=2)
            draw_centered_text(draw, (bx1 + bx2) / 2, bar_y + 11, f"[{start_i}..{i}]", F_MONO_SM, BG if is_act else MUTED)

        # Curved jump arrows between consecutive active indices
        for a, b in zip(active, active[1:]):
            xa = sx + (a - 1) * (bw + 12) + bw / 2
            xb = sx + (b - 1) * (bw + 12) + bw / 2
            col = AMBER if mode == "u" else GREEN
            draw_curved_arrow(draw, xa, 390, xb, 390, lift=-52, color=col,
                              label=f"+{a & -a}" if mode == "u" else f"-{a & -a}")

        frames.append(img)
        durs.append(2200 if idx == len(steps) else 1500)
    save_gif("data-structures/fenwick-tree-1d/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 2. 2D Fenwick Tree
# ---------------------------------------------------------------------------
def gen_bit_2d():
    grid = [
        [2, 1, 3, 4],
        [5, 2, 1, 2],
        [1, 4, 3, 1],
        [2, 3, 2, 5],
    ]
    def psum(r, c):
        return sum(grid[i][j] for i in range(r) for j in range(c))

    steps = [
        ("intro", None, "2D Fenwick Tree computes any submatrix sum via 4 prefix queries", "Goal: SUM of submatrix (2,2) to (4,4)"),
        ("add", (4, 4), f"+ prefix(4, 4) = {psum(4, 4)}: covers the entire (1,1)..(4,4) rectangle", f"Running Total = +{psum(4, 4)}"),
        ("sub1", (1, 4), f"- prefix(1, 4) = {psum(1, 4)}: subtract top strip outside rows [2..4]", f"Running Total = {psum(4, 4)} - {psum(1, 4)} = {psum(4, 4) - psum(1, 4)}"),
        ("sub2", (4, 1), f"- prefix(4, 1) = {psum(4, 1)}: subtract left strip outside cols [2..4]", f"Running Total = {psum(4, 4) - psum(1, 4)} - {psum(4, 1)} = {psum(4, 4) - psum(1, 4) - psum(4, 1)}"),
        ("add2", (1, 1), f"+ prefix(1, 1) = {psum(1, 1)}: add back top-left overlap subtracted twice!", f"Final Submatrix Sum = {psum(4,4)-psum(1,4)-psum(4,1)+psum(1,1)} in O(log N * log M)!"),
    ]
    frames, durs = [], []
    for idx, (mode, rect, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("2D Fenwick Tree (Inclusion-Exclusion)", "Data Structure", "O(log N log M)", idx, len(steps), cap, form)
        cell = 112
        ox, oy = 180, 210
        for r in range(4):
            draw_centered_text(draw, ox - 36, oy + r * cell + cell / 2, f"r{r+1}", F_MONO_SM, MUTED)
        for c in range(4):
            draw_centered_text(draw, ox + c * cell + cell / 2, oy - 28, f"c{c+1}", F_MONO_SM, MUTED)

        for r in range(4):
            for c in range(4):
                x, y = ox + c * cell, oy + r * cell
                in_target = (r >= 1 and c >= 1)
                bg, border, fg = SURFACE2, BORDER, TEXT
                if mode == "intro" and in_target:
                    bg, border, fg = BLUE_BG, BLUE, BLUE
                elif mode == "add":
                    bg, border, fg = GREEN_BG, GREEN, GREEN
                elif mode == "sub1" and r < 1:
                    bg, border, fg = RED_BG, RED, RED
                elif mode == "sub2" and c < 1:
                    bg, border, fg = RED_BG, RED, RED
                elif mode == "add2" and r < 1 and c < 1:
                    bg, border, fg = AMBER_BG, AMBER, AMBER
                elif mode == "add2" and in_target:
                    bg, border, fg = GREEN_BG, GREEN, GREEN
                draw_box(draw, x + 5, y + 5, cell - 10, cell - 10, grid[r][c], bg=bg, border=border, fg=fg)

        # Right-hand formula breakdown card
        rx = 740
        draw.rounded_rectangle([rx, 210, W - 90, 650], radius=16, fill=SURFACE, outline=BORDER, width=2)
        draw.text((rx + 32, 236), "Inclusion-Exclusion Breakdown", font=F_HEAD, fill=TEXT)
        terms = [
            ("+ prefix(r2, c2)       = prefix(4, 4)", f"+{psum(4,4)}", GREEN, mode in ("add", "sub1", "sub2", "add2")),
            ("- prefix(r1-1, c2)     = prefix(1, 4)", f"-{psum(1,4)}", RED, mode in ("sub1", "sub2", "add2")),
            ("- prefix(r2, c1-1)     = prefix(4, 1)", f"-{psum(4,1)}", RED, mode in ("sub2", "add2")),
            ("+ prefix(r1-1, c1-1)   = prefix(1, 1)", f"+{psum(1,1)}", AMBER, mode == "add2"),
        ]
        for ti, (label, val, col, active) in enumerate(terms):
            ty = 304 + ti * 76
            draw.rounded_rectangle([rx + 28, ty, W - 118, ty + 58], radius=10,
                                   fill=SURFACE2 if active else BG, outline=col if active else BORDER, width=2)
            draw.text((rx + 46, ty + 14), label, font=F_MONO_SM, fill=TEXT if active else MUTED)
            draw.text((W - 210, ty + 14), val, font=F_MONO, fill=col if active else MUTED)

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("data-structures/fenwick-tree-2d/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 3. Segment Tree (RMQ + Point Update)
# ---------------------------------------------------------------------------
def gen_segment_tree():
    # Leaves: [5, 2, 8, 1, 4, 7, 3, 6]
    leaves = [5, 2, 8, 1, 4, 7, 3, 6]
    # 1-indexed binary heap of size 15
    tree = [0] * 16
    for i in range(8):
        tree[8 + i] = leaves[i]
    for i in range(7, 0, -1):
        tree[i] = min(tree[2 * i], tree[2 * i + 1])
    ranges = {
        1: "[1..8]", 2: "[1..4]", 3: "[5..8]", 4: "[1..2]", 5: "[3..4]", 6: "[5..6]", 7: "[7..8]",
        8: "[1]", 9: "[2]", 10: "[3]", 11: "[4]", 12: "[5]", 13: "[6]", 14: "[7]", 15: "[8]",
    }
    pos = {}
    ys = [215, 340, 470, 610]
    for lvl in range(4):
        cnt = 1 << lvl
        start = 1 << lvl
        span = (W - 220) / cnt
        for k in range(cnt):
            pos[start + k] = (110 + span * (k + 0.5), ys[lvl])

    steps = [
        ("build", [], [], "Each node caches min(left, right) over its array interval", "Array = [5, 2, 8, 1, 4, 7, 3, 6]  |  Identity for min = +INF"),
        ("query", [1], [], "Query RMQ(2, 6): root [1..8] partially overlaps [2..6] -> split", "Recurse into [1..4] and [5..8]"),
        ("query", [1, 2, 3], [6], "Node [5..6] is COMPLETELY inside [2..6] -> return 4 immediately!", "Left [1..4] splits; right [7..8] is outside -> returns +INF"),
        ("query", [1, 2, 3, 4], [6, 5, 9], "Exact cover found: [2]=2, [3..4]=1, [5..6]=4 -> min(2, 1, 4) = 1", "Only 3 cached nodes combined in O(log N)!"),
        ("update", [11], [], "Point update: set A[4] = 9 (was 1) at leaf [4]", "Walk down to leaf index 11 and replace 1 -> 9"),
        ("update", [11, 5, 2, 1], [11, 5, 2, 1], "Recompute min bottom-up along the root path: [3..4]=8, [1..4]=2, [1..8]=2", "Only O(log N) = 4 ancestors updated!"),
    ]
    frames, durs = [], []
    for idx, (mode, visited, matched, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Segment Tree (RMQ & Point Update)", "Data Structure", "O(log N)", idx, len(steps), cap, form)
        cur = list(tree)
        if mode == "update":
            cur[11] = 9
            if 5 in matched: cur[5] = min(cur[10], cur[11])
            if 2 in matched: cur[2] = min(cur[4], cur[5])
            if 1 in matched: cur[1] = min(cur[2], cur[3])

        # Edges
        for i in range(1, 8):
            for ch in (2 * i, 2 * i + 1):
                col = AMBER if (mode == "update" and ch in matched and i in matched) else (
                    BLUE if (ch in visited or ch in matched) and i in visited else BORDER)
                draw.line([pos[i], pos[ch]], fill=col, width=4 if col != BORDER else 2)

        # Nodes
        for i in range(1, 16):
            cx, cy = pos[i]
            r = 44 if i < 8 else 38
            if i in matched:
                bg, bd, fg = (AMBER_BG, AMBER, AMBER) if mode == "update" else (GREEN_BG, GREEN, GREEN)
            elif i in visited:
                bg, bd, fg = BLUE_BG, BLUE, BLUE
            else:
                bg, bd, fg = SURFACE2, BORDER, TEXT
            draw_circle_node(draw, cx, cy, r, cur[i], bg=bg, border=bd, fg=fg,
                             font=F_MONO_LG if i < 8 else F_MONO)
            draw_centered_text(draw, cx, cy + r + 20, ranges[i], F_MONO_SM, bd if i in visited or i in matched else MUTED)

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("data-structures/segment-tree/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 4. Trie (Prefix Tree)
# ---------------------------------------------------------------------------
def gen_trie():
    # Nodes for words: "cat", "car", "dog"
    nodes = {
        "root": (820, 200, "root", False),
        "c": (560, 340, "c", False),
        "d": (1080, 340, "d", False),
        "ca": (560, 480, "a", False),
        "do": (1080, 480, "o", False),
        "cat": (420, 620, "t", True),
        "car": (700, 620, "r", True),
        "dog": (1080, 620, "g", True),
    }
    edges = [("root", "c"), ("root", "d"), ("c", "ca"), ("ca", "cat"), ("ca", "car"), ("d", "do"), ("do", "dog")]
    steps = [
        (["root", "c", "ca", "cat"], ["root", "c", "ca", "cat"], "Insert 'cat': allocate path c -> a -> t and mark 't' as word-end", "Time per word: O(L) where L = word length"),
        (["root", "c", "ca", "cat", "car"], ["root", "c", "ca", "car"], "Insert 'car': reuse shared prefix 'ca', branch only at 'r'!", "Shared prefixes save space and enable fast autocomplete"),
        (["root", "c", "ca", "cat", "car", "d", "do", "dog"], ["root", "d", "do", "dog"], "Insert 'dog': allocate new branch d -> o -> g from root", "Dictionary now stores: {cat, car, dog}"),
        (["root", "c", "ca", "cat", "car", "d", "do", "dog"], ["root", "c", "ca"], "Autocomplete('ca'): walk root -> c -> a in O(2) steps", "Subtree under node 'a' holds every word starting with 'ca'"),
        (["root", "c", "ca", "cat", "car", "d", "do", "dog"], ["ca", "cat", "car"], "DFS from 'ca' collects terminal nodes -> ['car', 'cat']", "Exact match & prefix queries never touch 'dog' branch!"),
    ]
    frames, durs = [], []
    for idx, (present, active, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Trie (Prefix Tree & Autocomplete)", "Data Structure", "O(L)", idx, len(steps), cap, form)
        for u, v in edges:
            if u in present and v in present:
                hi = (u in active and v in active)
                col = GREEN if idx == len(steps) and hi else (BLUE if hi else BORDER)
                draw_arrow(draw, nodes[u][0], nodes[u][1], nodes[v][0], nodes[v][1],
                           color=col, width=5 if hi else 3, shrink1=44, shrink2=44)
        for k in present:
            x, y, lbl, is_end = nodes[k]
            hi = k in active
            if is_end and hi:
                bg, bd, fg = GREEN_BG, GREEN, GREEN
            elif hi:
                bg, bd, fg = BLUE_BG, BLUE, BLUE
            elif is_end:
                bg, bd, fg = PURPLE_BG, PURPLE, PURPLE
            else:
                bg, bd, fg = SURFACE2, BORDER, TEXT
            draw_circle_node(draw, x, y, 42, lbl, bg=bg, border=bd, fg=fg,
                             badge="END" if is_end else None, badge_color=GREEN if hi else PURPLE)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("data-structures/trie/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 5. Bellman-Ford
# ---------------------------------------------------------------------------
def gen_bellman_ford():
    npos = {0: (250, 440), 1: (620, 270), 2: (620, 600), 3: (1060, 440)}
    edges = [(0, 1, 4), (0, 2, 5), (2, 1, -3), (1, 3, 2), (2, 3, 6)]
    steps = [
        ([0, "INF", "INF", "INF"], None, "Initialize dist[src=0] = 0, all other vertices = INF", "V = 4 vertices -> perform at most V - 1 = 3 relaxation passes"),
        ([0, 4, 5, "INF"], (0, 1), "Pass 1: relax edges from 0 -> dist[1] = 4, dist[2] = 5", "dist[1] = min(INF, 0+4) = 4  |  dist[2] = min(INF, 0+5) = 5"),
        ([0, 2, 5, 6], (2, 1), "Pass 1 (cont): negative edge (2->1, -3) improves dist[1]: 4 -> 2!", "dist[1] = min(4, 5 + (-3)) = 2  |  dist[3] = 4+2 = 6"),
        ([0, 2, 5, 4], (1, 3), "Pass 2: updated dist[1] = 2 propagates along (1->3, +2) -> dist[3] = 4!", "dist[3] = min(6, 2 + 2) = 4"),
        ([0, 2, 5, 4], None, "Pass 3 & V-th check: no edge relaxes -> optimal distances, no neg cycle!", "Final shortest distances from 0: [0, 2, 5, 4]"),
    ]
    frames, durs = [], []
    for idx, (dist, hi_edge, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Bellman-Ford Shortest Path", "Graph", "O(V * E)", idx, len(steps), cap, form)
        for u, v, w in edges:
            is_hi = (hi_edge == (u, v))
            col = AMBER if is_hi else (RED if w < 0 else MUTED)
            off = (-36, 0) if (u, v) == (2, 1) else (0, -24)
            draw_arrow(draw, npos[u][0], npos[u][1], npos[v][0], npos[v][1],
                       color=col, width=6 if is_hi else 3, shrink1=48, shrink2=48,
                       label=f"{w:+d}" if w < 0 else str(w), label_offset=off)
        for u, (x, y) in npos.items():
            is_upd = (hi_edge and hi_edge[1] == u)
            bg = GREEN_BG if idx == len(steps) else (AMBER_BG if is_upd else (BLUE_BG if u == 0 else SURFACE2))
            bd = GREEN if idx == len(steps) else (AMBER if is_upd else (BLUE if u == 0 else BORDER))
            draw_circle_node(draw, x, y, 46, str(u), bg=bg, border=bd, fg=bd if bd != BORDER else TEXT,
                             badge=f"d={dist[u]}", badge_color=GREEN if idx == len(steps) else AMBER)
        # Distance table on right
        tx = 1230
        draw.text((tx, 240), "dist[] Table", font=F_HEAD, fill=TEXT)
        for u in range(4):
            y = 300 + u * 86
            draw_box(draw, tx, y, 280, 68, f"node {u} : {dist[u]}",
                     bg=GREEN_BG if idx == len(steps) else SURFACE2,
                     border=GREEN if idx == len(steps) else BORDER, font=F_MONO)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("graphs/bellman-ford/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 6. Floyd-Warshall
# ---------------------------------------------------------------------------
def gen_floyd_warshall():
    INF = 999
    mats = [
        ("init", -1, [[0, 3, INF, 7], [8, 0, 2, INF], [5, INF, 0, 1], [2, INF, INF, 0]], [],
         "Start with direct edge weights (INF = no direct edge)", "dp[i][j] = shortest path from i to j using intermediates {}"),
        ("k=0", 0, [[0, 3, INF, 7], [8, 0, 2, 15], [5, 8, 0, 1], [2, 5, INF, 0]], [(1, 3), (2, 1), (3, 1)],
         "Intermediate k = 0: allow paths i -> 0 -> j (updates 3 pairs!)", "dist[3][1] = min(INF, 2+3) = 5  |  dist[2][1] = 5+3 = 8"),
        ("k=1", 1, [[0, 3, 5, 7], [8, 0, 2, 15], [5, 8, 0, 1], [2, 5, 7, 0]], [(0, 2), (3, 2)],
         "Intermediate k = 1: allow paths via node 1 -> improves (0,2) & (3,2)", "dist[0][2] = min(INF, 3+2) = 5  |  dist[3][2] = min(INF, 5+2) = 7"),
        ("k=2", 2, [[0, 3, 5, 6], [7, 0, 2, 3], [5, 8, 0, 1], [2, 5, 7, 0]], [(0, 3), (1, 0), (1, 3)],
         "Intermediate k = 2: shortcuts via node 2 tighten (0,3), (1,0), (1,3)", "dist[1][3] = min(15, 2+1) = 3  |  dist[0][3] = min(7, 5+1) = 6"),
        ("k=3", 3, [[0, 3, 5, 6], [5, 0, 2, 3], [3, 6, 0, 1], [2, 5, 7, 0]], [(1, 0), (2, 0), (2, 1)],
         "Intermediate k = 3: final shortcuts via 3 -> All-Pairs Shortest Paths complete!", "dist[2][0] = 1+2 = 3  |  dist[1][0] = 3+2 = 5"),
    ]
    frames, durs = [], []
    for idx, (tag, k, mat, changed, cap, form) in enumerate(mats, 1):
        img, draw = make_frame("Floyd-Warshall (All-Pairs Shortest Path)", "Graph", "O(V^3)", idx, len(mats), cap, form)
        cell = 112
        ox, oy = 180, 220
        for i in range(4):
            col_lbl = AMBER if i == k else MUTED
            draw_centered_text(draw, ox - 38, oy + i * cell + cell / 2, f"{i}", F_MONO_LG, col_lbl)
            draw_centered_text(draw, ox + i * cell + cell / 2, oy - 30, f"{i}", F_MONO_LG, col_lbl)
        for i in range(4):
            for j in range(4):
                x, y = ox + j * cell, oy + i * cell
                val = "INF" if mat[i][j] >= INF else str(mat[i][j])
                if (i, j) in changed:
                    bg, bd, fg = GREEN_BG, GREEN, GREEN
                elif i == k or j == k:
                    bg, bd, fg = AMBER_BG, AMBER, AMBER
                else:
                    bg, bd, fg = SURFACE2, BORDER, MUTED if val == "INF" else TEXT
                draw_box(draw, x + 5, y + 5, cell - 10, cell - 10, val, bg=bg, border=bd, fg=fg)

        # Right panel: explanation of pivot k
        rx = 740
        draw.rounded_rectangle([rx, 220, W - 90, 658], radius=16, fill=SURFACE, outline=BORDER, width=2)
        draw.text((rx + 36, 250), "Pivot Relaxation Rule", font=F_HEAD, fill=TEXT)
        draw_box(draw, rx + 36, 310, W - 90 - rx - 72, 82, "dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])",
                 bg=BLUE_BG, border=BLUE, fg=BLUE, font=F_MONO_SM)
        draw.text((rx + 36, 430), f"Current intermediate k :  {k if k >= 0 else 'None (initial)'}", font=F_BODY, fill=AMBER if k >= 0 else MUTED)
        draw.text((rx + 36, 486), f"Cells updated this pass:  {len(changed)}", font=F_BODY, fill=GREEN if changed else MUTED)
        draw.text((rx + 36, 550), "Amber row/col = paths entering/leaving pivot k", font=F_SMALL, fill=AMBER)
        draw.text((rx + 36, 592), "Green cells = strictly shorter path found!", font=F_SMALL, fill=GREEN)
        frames.append(img)
        durs.append(2400 if idx == len(mats) else 1500)
    save_gif("graphs/floyd-warshall/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 7. Shortest Path in DAG
# ---------------------------------------------------------------------------
def gen_dag_sp():
    # Topo order: 0 -> 1 -> 2 -> 3 -> 4
    npos = {0: (210, 400), 1: (500, 260), 2: (500, 540), 3: (860, 400), 4: (1220, 400)}
    edges = [(0, 1, 2), (0, 2, 6), (1, 2, 3), (1, 3, 7), (2, 3, 1), (3, 4, 2)]
    order = [0, 1, 2, 3, 4]
    steps = [
        (-1, [0, "INF", "INF", "INF", "INF"], "Step 1: Compute Topological Sort via DFS -> [0, 1, 2, 3, 4]", "Because graph is a DAG, all edges point left-to-right in topo order"),
        (0, [0, 2, 6, "INF", "INF"], "Process u = 0: relax (0->1, +2) and (0->2, +6)", "dist[1] = 2  |  dist[2] = 6"),
        (1, [0, 2, 5, 9, "INF"], "Process u = 1: relax (1->2, +3) improves dist[2]: 6 -> 5; dist[3] = 9", "dist[2] = min(6, 2+3) = 5  |  dist[3] = 2+7 = 9"),
        (2, [0, 2, 5, 6, "INF"], "Process u = 2: relax (2->3, +1) improves dist[3]: 9 -> 6!", "dist[3] = min(9, 5+1) = 6"),
        (3, [0, 2, 5, 6, 8], "Process u = 3: relax (3->4, +2) -> dist[4] = 8. Single linear pass done!", "Faster than Dijkstra O(E log V) — works even with negative edges in O(V+E)!"),
    ]
    frames, durs = [], []
    for idx, (cur_u, dist, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Shortest Path in a DAG", "Graph", "O(V + E)", idx, len(steps), cap, form)
        # Topo order bar at top
        draw.text((90, 165), "Topo Order:", font=F_BODY, fill=MUTED)
        for ti, node in enumerate(order):
            bx = 270 + ti * 120
            done = cur_u >= node
            is_cur = cur_u == node
            draw_box(draw, bx, 154, 84, 52, str(node),
                     bg=AMBER_BG if is_cur else (GREEN_BG if done else SURFACE2),
                     border=AMBER if is_cur else (GREEN if done else BORDER),
                     fg=AMBER if is_cur else (GREEN if done else TEXT), font=F_MONO)
            if ti < 4:
                draw_arrow(draw, bx + 86, 180, bx + 118, 180, color=MUTED, width=3)

        for u, v, w in edges:
            hi = (u == cur_u)
            col = AMBER if hi else MUTED
            draw_arrow(draw, npos[u][0], npos[u][1], npos[v][0], npos[v][1],
                       color=col, width=5 if hi else 3, shrink1=46, shrink2=46, label=str(w))
        for u, (x, y) in npos.items():
            is_cur = (u == cur_u)
            bg = AMBER_BG if is_cur else (GREEN_BG if idx == len(steps) else (BLUE_BG if u < cur_u else SURFACE2))
            bd = AMBER if is_cur else (GREEN if idx == len(steps) else (BLUE if u < cur_u else BORDER))
            draw_circle_node(draw, x, y, 44, str(u), bg=bg, border=bd, fg=bd if bd != BORDER else TEXT,
                             badge=f"d={dist[u]}", badge_color=GREEN if idx == len(steps) else AMBER)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("graphs/shortest-path-dag/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 8. Tree Diameter (Two-Pass DFS)
# ---------------------------------------------------------------------------
def gen_tree_diameter():
    # Tree: 1-2, 2-3, 2-4, 4-5, 5-6, 4-7 -> diameter is 3-2-4-5-6 (length 4)
    npos = {1: (320, 260), 2: (560, 380), 3: (320, 560), 4: (860, 380), 5: (1120, 290), 6: (1360, 290), 7: (1120, 540)}
    edges = [(1, 2), (2, 3), (2, 4), (4, 5), (5, 6), (4, 7)]
    diam_edges = {(2, 3), (2, 4), (4, 5), (5, 6)}
    steps = [
        ("p1", 1, {1: 0, 2: 1, 3: 2, 4: 2, 5: 3, 6: 4, 7: 3}, [],
         "Pass 1: Run DFS from arbitrary root (node 1) to compute all distances", "Distances from 1: d[6] = 4 is maximum -> endpoint u = 6"),
        ("u", 6, {1: 0, 2: 1, 3: 2, 4: 2, 5: 3, 6: 4, 7: 3}, [6],
         "Theorem: The farthest node from ANY root is guaranteed to be a diameter endpoint!", "Found first diameter endpoint: u = 6"),
        ("p2", 6, {6: 0, 5: 1, 4: 2, 7: 3, 2: 3, 1: 4, 3: 4}, [6, 5, 4, 2, 3],
         "Pass 2: Reset distances and run DFS starting from endpoint u = 6", "Farthest node from 6 is node 3 (or 1) at distance 4"),
        ("done", 6, {6: 0, 5: 1, 4: 2, 7: 3, 2: 3, 1: 4, 3: 4}, [6, 5, 4, 2, 3],
         "Diameter = max distance in Pass 2 = 4 edges (path 6 - 5 - 4 - 2 - 3)!", "Total work: just 2 linear DFS traversals = O(N)"),
    ]
    frames, durs = [], []
    for idx, (mode, start, dist, path, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Tree Diameter (Two-Pass DFS)", "Tree", "O(N)", idx, len(steps), cap, form)
        for u, v in edges:
            on_diam = (mode in ("p2", "done") and ((u, v) in diam_edges or (v, u) in diam_edges))
            draw.line([npos[u], npos[v]], fill=GREEN if on_diam else BORDER, width=7 if on_diam else 4)
        for u, (x, y) in npos.items():
            if u in path and mode in ("p2", "done"):
                bg, bd, fg = GREEN_BG, GREEN, GREEN
            elif u == start:
                bg, bd, fg = AMBER_BG, AMBER, AMBER
            else:
                bg, bd, fg = BLUE_BG if mode == "p1" else SURFACE2, BLUE if mode == "p1" else BORDER, TEXT
            draw_circle_node(draw, x, y, 44, str(u), bg=bg, border=bd, fg=fg,
                             badge=f"d={dist[u]}", badge_color=GREEN if u in path else BLUE)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("trees/tree-diameter/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 9. Binary Lifting (k-th Ancestor)
# ---------------------------------------------------------------------------
def gen_binary_lifting():
    # Chain 1 - 2 - 3 - 4 - 5 - 6 - 7 - 8 (find 5th ancestor of node 8 -> 5 = 4 + 1 = 2^2 + 2^0)
    xs = [180 + i * 182 for i in range(8)]
    y = 470
    steps = [
        (8, [], "Precompute up[u][j] = 2^j-th ancestor of u via up[u][j] = up[up[u][j-1]][j-1]", "Query: kth_ancestor(node=8, k=5)  |  5 in binary = 101 (4 + 1)"),
        (4, [(8, 4, "2^2 = 4")], "Bit 2 is set (k = 5 >= 4): jump 4 steps at once using up[8][2] = 4!", "node: 8 -> 4  |  remaining k: 5 - 4 = 1"),
        (4, [(8, 4, "2^2 = 4")], "Bit 1 is 0 (remaining k = 1 < 2): skip 2^1 jump", "node = 4  |  remaining k = 1"),
        (3, [(8, 4, "2^2 = 4"), (4, 3, "2^0 = 1")], "Bit 0 is set (k = 1 >= 1): jump 1 step using up[4][0] = 3 -> Answer: 3!", "Reached 5th ancestor in 2 jumps instead of 5 -> O(log N)!"),
    ]
    frames, durs = [], []
    for idx, (cur, jumps, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Binary Lifting (k-th Ancestor)", "Tree", "O(log N)", idx, len(steps), cap, form)
        # Draw binary decomposition pills of k=5
        draw.text((120, 175), "Decompose k = 5 into powers of 2:", font=F_HEAD, fill=MUTED)
        bits = [("2^2 = 4 (bit 2 = 1)", idx >= 2, PURPLE), ("2^1 = 2 (bit 1 = 0)", False, MUTED), ("2^0 = 1 (bit 0 = 1)", idx >= 4, GREEN)]
        bx = 120
        for txt, on, col in bits:
            pw, _ = draw_pill(draw, bx, 224, txt, F_MONO_SM, PURPLE_BG if (on and col == PURPLE) else (GREEN_BG if on else SURFACE2),
                              col if on else MUTED, border=col if on else BORDER)
            bx += pw + 24

        # Base tree chain edges
        for i in range(7):
            draw.line([(xs[i], y), (xs[i + 1], y)], fill=BORDER, width=4)
        # Jump arcs
        for u, v, lbl in jumps:
            lift = -150 if (u - v) > 1 else -90
            col = PURPLE if (u - v) > 1 else GREEN
            draw_curved_arrow(draw, xs[u - 1], y - 42, xs[v - 1], y - 42, lift=lift, color=col, width=5, label=lbl)

        for i in range(1, 9):
            is_cur = (i == cur)
            is_start = (i == 8)
            bg = GREEN_BG if (idx == len(steps) and is_cur) else (AMBER_BG if is_cur else (BLUE_BG if is_start else SURFACE2))
            bd = GREEN if (idx == len(steps) and is_cur) else (AMBER if is_cur else (BLUE if is_start else BORDER))
            draw_circle_node(draw, xs[i - 1], y, 42, str(i), bg=bg, border=bd, fg=bd if bd != BORDER else TEXT)
            draw_centered_text(draw, xs[i - 1], y + 66, f"d={i-1}", F_MONO_SM, MUTED)

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("trees/binary-lifting/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 10. Lowest Common Ancestor (LCA)
# ---------------------------------------------------------------------------
def gen_lca():
    npos = {
        1: (820, 200),
        2: (520, 310), 3: (1120, 310),
        4: (360, 440), 5: (680, 440), 6: (1120, 440),
        7: (260, 570), 8: (460, 570), 9: (680, 570),
        10: (260, 680),
    }
    edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (4, 7), (4, 8), (5, 9), (7, 10)]
    depths = {1: 0, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 3, 8: 3, 9: 3, 10: 4}
    steps = [
        (10, 9, [], None, "Query LCA(u=10, v=9): depth[10] = 4, depth[9] = 3 -> unequal depths", "Phase 1: Lift deeper node u=10 by diff = 4 - 3 = 1"),
        (7, 9, [(10, 7, "lift 2^0")], None, "Lift u from 10 -> 7. Now depth[7] = depth[9] = 3!", "Phase 2: Lift u & v together while up[u][j] != up[v][j]"),
        (4, 5, [(7, 4, "2^0"), (9, 5, "2^0")], None, "Try j=1 (2^1=2): up[7][1]=2 == up[9][1]=2 (overshoot!). Try j=0: lift 7->4, 9->5", "Both land just below their LCA!"),
        (4, 5, [], 2, "Return parent up[4][0] = 2 -> LCA(10, 9) = 2!", "Answered in O(log N) using Binary Lifting table"),
    ]
    frames, durs = [], []
    for idx, (u_node, v_node, arcs, ans, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Lowest Common Ancestor (Binary Lifting)", "Tree", "O(log N)", idx, len(steps), cap, form)
        for a, b in edges:
            draw.line([npos[a], npos[b]], fill=BORDER, width=4)
        for a, b, lbl in arcs:
            draw_curved_arrow(draw, npos[a][0] - 25, npos[a][1], npos[b][0] - 25, npos[b][1], lift=-40, color=PURPLE, label=lbl)
        for k, (x, y) in npos.items():
            if k == ans:
                bg, bd, fg = GREEN_BG, GREEN, GREEN
            elif k == u_node:
                bg, bd, fg = AMBER_BG, AMBER, AMBER
            elif k == v_node:
                bg, bd, fg = BLUE_BG, BLUE, BLUE
            else:
                bg, bd, fg = SURFACE2, BORDER, TEXT
            tag = "LCA!" if k == ans else ("u" if k == u_node else ("v" if k == v_node else None))
            draw_circle_node(draw, x, y, 36, str(k), bg=bg, border=bd, fg=fg, font=F_MONO,
                             badge=tag, badge_color=bd)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("trees/lca/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 11. 0/1 Knapsack (1D Space-Optimized DP)
# ---------------------------------------------------------------------------
def gen_knapsack():
    items = [(2, 3), (3, 4), (4, 5)]  # (weight, value), capacity = 5
    steps = [
        (-1, [0, 0, 0, 0, 0, 0], None, "Items (w,v): #1(2,3), #2(3,4), #3(4,5)  |  Capacity W = 5", "Initialize 1D dp[0..5] = 0"),
        (0, [0, 0, 3, 3, 3, 3], (2, 5), "Item #1 (w=2, v=3): sweep w = 5 down to 2 so item #1 is used ONCE", "dp[w] = max(dp[w], dp[w - 2] + 3) -> dp[2..5] = 3"),
        (1, [0, 0, 3, 4, 4, 7], (3, 5), "Item #2 (w=3, v=4): sweep w = 5 down to 3 -> dp[5] = max(3, dp[2]+4) = 7!", "Backward sweep guarantees dp[2] still reflects Item #1 only!"),
        (2, [0, 0, 3, 4, 5, 7], (4, 5), "Item #3 (w=4, v=5): dp[4] = max(4, dp[0]+5) = 5; dp[5] stays 7", "Optimal Value = dp[5] = 7 (Items #1 + #2, weight 2+3 = 5)"),
    ]
    frames, durs = [], []
    for idx, (it, dp, rng, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("0/1 Knapsack (1D Backward-Sweep DP)", "Dynamic Programming", "O(N * W)", idx, len(steps), cap, form)
        # Item pills
        draw.text((120, 175), "Items:", font=F_HEAD, fill=MUTED)
        for i, (w, v) in enumerate(items):
            x = 260 + i * 330
            act = (i == it)
            draw_box(draw, x, 165, 290, 74, f"Item #{i+1}: w={w}, v={v}",
                     bg=AMBER_BG if act else SURFACE2, border=AMBER if act else BORDER, fg=AMBER if act else TEXT, font=F_MONO_SM)

        # Backward sweep arrow
        if rng:
            x_right = 190 + rng[1] * 212 + 95
            x_left = 190 + rng[0] * 212 + 95
            draw_arrow(draw, x_right, 330, x_left, 330, color=PURPLE, width=5, label="backward sweep: w = W .. w[i]")

        # DP array
        draw.text((120, 380), "1D DP Array  dp[w] = max value for capacity w:", font=F_HEAD, fill=MUTED)
        for w in range(6):
            x = 190 + w * 212
            hi = (rng is not None and rng[0] <= w <= rng[1])
            ans = (idx == len(steps) and w == 5)
            bg = GREEN_BG if ans else (BLUE_BG if hi else SURFACE2)
            bd = GREEN if ans else (BLUE if hi else BORDER)
            draw_box(draw, x, 435, 190, 130, dp[w], f"w = {w}", bg=bg, border=bd, fg=bd if (ans or hi) else TEXT)

        # Highlight transition arrow for dp[5] = dp[2] + 4
        if it == 1:
            draw_curved_arrow(draw, 190 + 2 * 212 + 95, 570, 190 + 5 * 212 + 95, 570, lift=90, color=GREEN, label="+v=4 (3+4=7)")

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("dynamic-programming/knapsack-01/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 12. Coin Change (Combinations DP)
# ---------------------------------------------------------------------------
def gen_coin_change():
    # Coins = [1, 2, 5], target = 5
    steps = [
        (None, [1, 0, 0, 0, 0, 0], "Coins = [1, 2, 5], Target = 5  |  Base case: dp[0] = 1 (empty set)", "Outer loop over coins avoids counting duplicate permutations"),
        (1, [1, 1, 1, 1, 1, 1], "Coin = 1: sweep sum = 1..5 -> dp[s] += dp[s - 1]", "Using only {1}: 1 way to make every sum [1..5]"),
        (2, [1, 1, 2, 2, 3, 3], "Coin = 2: sweep sum = 2..5 -> dp[s] += dp[s - 2]", "Now {1, 2} forms sum 5 in 3 ways: 1+1+1+1+1, 2+1+1+1, 2+2+1"),
        (5, [1, 1, 2, 2, 3, 4], "Coin = 5: dp[5] += dp[0] -> 3 + 1 = 4 total combinations!", "Ways for 5: {1x5}, {2,1,1,1}, {2,2,1}, {5}"),
    ]
    frames, durs = [], []
    for idx, (coin, dp, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Coin Change (Number of Combinations)", "Dynamic Programming", "O(N * S)", idx, len(steps), cap, form)
        draw.text((120, 175), "Coins:", font=F_HEAD, fill=MUTED)
        for ci, c in enumerate([1, 2, 5]):
            act = (c == coin)
            draw_circle_node(draw, 320 + ci * 150, 195, 42, f"{c}",
                             bg=AMBER_BG if act else SURFACE2, border=AMBER if act else BORDER, fg=AMBER if act else TEXT)

        draw.text((120, 340), "DP Array  dp[s] = ways to form sum s:", font=F_HEAD, fill=MUTED)
        for s in range(6):
            x = 190 + s * 212
            ans = (idx == len(steps) and s == 5)
            upd = (coin is not None and s >= coin)
            bg = GREEN_BG if ans else (BLUE_BG if upd else SURFACE2)
            bd = GREEN if ans else (BLUE if upd else BORDER)
            draw_box(draw, x, 400, 190, 130, dp[s], f"sum = {s}", bg=bg, border=bd, fg=bd if (ans or upd) else TEXT)
        if coin is not None:
            src_s = 5 - coin
            draw_curved_arrow(draw, 190 + src_s * 212 + 95, 535, 190 + 5 * 212 + 95, 535, lift=95,
                              color=AMBER, label=f"+coin {coin}")

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("dynamic-programming/coin-change/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 13. Longest Common Subsequence (LCS)
# ---------------------------------------------------------------------------
def gen_lcs():
    x_str, y_str = "ABCB", "BDCB"  # LCS = "BCB" (len 3)
    m, n = len(x_str), len(y_str)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if x_str[i - 1] == y_str[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    trace = [(4, 4), (3, 3), (2, 2), (2, 1), (1, 1)]
    steps = [
        (0, [], "Compare X = 'ABCB' vs Y = 'BDCB'  |  Base row/col = 0", "If X[i-1] == Y[j-1]: diag + 1  else: max(up, left)"),
        (1, [], "Row 1 (X='A'): no match with 'BDCB' -> row remains 0", "All cells carry max(up, left) = 0"),
        (2, [], "Row 2 (X='B'): matches Y[0]='B' & Y[3]='B' -> diagonal +1 = 1!", "dp[2][1] = dp[1][0] + 1 = 1  |  dp[2][4] = 1"),
        (3, [], "Row 3 (X='C'): matches Y[2]='C' -> dp[3][3] = dp[2][2] + 1 = 2!", "Subsequence so far: 'BC' (length 2)"),
        (4, [], "Row 4 (X='B'): matches Y[3]='B' -> dp[4][4] = dp[3][3] + 1 = 3!", "LCS length = dp[4][4] = 3"),
        (4, [(4, 4), (3, 3), (2, 1)], "Backtrack diagonal matches (dir==7) -> LCS = 'BCB'!", "Matched pairs: (4,4)='B', (3,3)='C', (2,1)='B'"),
    ]
    frames, durs = [], []
    for idx, (filled_row, hi_cells, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Longest Common Subsequence (LCS)", "Dynamic Programming", "O(M * N)", idx, len(steps), cap, form)
        cell = 92
        ox, oy = 240, 225
        for j, ch in enumerate(["-"] + list(y_str)):
            draw_centered_text(draw, ox + j * cell + cell / 2, oy - 30, ch, F_MONO_LG, CYAN if j > 0 else MUTED)
        for i, ch in enumerate(["-"] + list(x_str)):
            draw_centered_text(draw, ox - 36, oy + i * cell + cell / 2, ch, F_MONO_LG, CYAN if i > 0 else MUTED)

        for i in range(m + 1):
            for j in range(n + 1):
                cx, cy = ox + j * cell, oy + i * cell
                show = (i <= filled_row or i == 0 or j == 0)
                val = str(dp[i][j]) if show else ""
                is_match = (i > 0 and j > 0 and i <= filled_row and x_str[i - 1] == y_str[j - 1])
                if (i, j) in hi_cells:
                    bg, bd, fg = GREEN_BG, GREEN, GREEN
                elif is_match and i == filled_row and not hi_cells:
                    bg, bd, fg = AMBER_BG, AMBER, AMBER
                elif i == filled_row and not hi_cells and i > 0:
                    bg, bd, fg = BLUE_BG, BLUE, BLUE
                else:
                    bg, bd, fg = SURFACE2, BORDER, TEXT if show else MUTED
                draw_box(draw, cx + 4, cy + 4, cell - 8, cell - 8, val, bg=bg, border=bd, fg=fg)

        # Right side summary card
        rx = 810
        draw.rounded_rectangle([rx, 225, W - 90, 680], radius=16, fill=SURFACE, outline=BORDER, width=2)
        draw.text((rx + 36, 255), "Transition Rules (Numpad dir)", font=F_HEAD, fill=TEXT)
        draw_box(draw, rx + 36, 315, 670, 64, "Match  (dir=7 ↖):  dp[i][j] = dp[i-1][j-1] + 1", bg=GREEN_BG, border=GREEN, fg=GREEN, font=F_MONO_SM)
        draw_box(draw, rx + 36, 398, 670, 64, "Skip X (dir=8 ↑):  dp[i][j] = dp[i-1][j]", bg=SURFACE2, border=BORDER, fg=TEXT, font=F_MONO_SM)
        draw_box(draw, rx + 36, 481, 670, 64, "Skip Y (dir=4 ←):  dp[i][j] = dp[i][j-1]", bg=SURFACE2, border=BORDER, fg=TEXT, font=F_MONO_SM)
        if hi_cells:
            draw_box(draw, rx + 36, 575, 670, 72, "Reconstructed LCS = \"BCB\" (length 3)", bg=AMBER_BG, border=AMBER, fg=AMBER, font=F_MONO)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("dynamic-programming/longest-common-subsequence/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 14. Travelling Salesman Problem (Held-Karp Bitmask DP)
# ---------------------------------------------------------------------------
def gen_tsp():
    # Classic 4-city matrix from Abhinav's original comment:
    # [[0,10,15,20],[10,0,35,25],[15,35,0,30],[20,25,30,0]] -> optimal tour 0-1-3-2-0 = 10+25+30+15 = 80
    npos = {0: (290, 270), 1: (690, 270), 3: (690, 580), 2: (290, 580)}
    all_edges = [(0, 1, 10), (0, 2, 15), (0, 3, 20), (1, 3, 25), (1, 2, 35), (2, 3, 30)]
    steps = [
        ("0001", [0], [], "Start at city 0: dp[mask=0001][0] = 0", "Bitmask tracks which subset of cities has been visited"),
        ("0011", [0, 1], [(0, 1)], "Expand mask 0001 -> 0011 (visit city 1): cost = 10", "dp[0011][1] = 10  |  (also computes dp[0101][2]=15, dp[1001][3]=20)"),
        ("1011", [0, 1, 3], [(0, 1), (1, 3)], "Expand mask 0011 -> 1011 (visit city 3): cost = 10 + 25 = 35", "dp[1011][3] = min over previous cities ending at 3 = 35"),
        ("1111", [0, 1, 3, 2], [(0, 1), (1, 3), (3, 2)], "Full mask 1111 (all cities visited, ending at 2): cost = 35 + 30 = 65", "dp[1111][2] = 65"),
        ("1111", [0, 1, 3, 2], [(0, 1), (1, 3), (3, 2), (2, 0)], "Close tour back to city 0 (+15): Minimum Tour Cost = 80!", "0 -> 1 -> 3 -> 2 -> 0 = 10 + 25 + 30 + 15 = 80 in O(N^2 * 2^N)"),
    ]
    frames, durs = [], []
    for idx, (mask_str, vis, tour_e, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Travelling Salesman (Held-Karp Bitmask DP)", "Dynamic Programming", "O(N^2 2^N)", idx, len(steps), cap, form)
        for u, v, w in all_edges:
            in_tour = (u, v) in tour_e or (v, u) in tour_e
            col = GREEN if (idx == len(steps) and in_tour) else (AMBER if in_tour else BORDER)
            draw.line([npos[u], npos[v]], fill=col, width=6 if in_tour else 2)
            mx, my = (npos[u][0] + npos[v][0]) / 2, (npos[u][1] + npos[v][1]) / 2
            if (u, v) == (0, 3): mx -= 44; my -= 24
            if (u, v) == (1, 2): mx += 44; my -= 24
            draw.rounded_rectangle([mx - 24, my - 16, mx + 24, my + 16], radius=8, fill=BG, outline=col, width=2)
            draw_centered_text(draw, mx, my, str(w), F_MONO_SM, col if in_tour else MUTED)
        for u, (x, y) in npos.items():
            in_v = u in vis
            bg = GREEN_BG if idx == len(steps) else (AMBER_BG if u == vis[-1] else (BLUE_BG if in_v else SURFACE2))
            bd = GREEN if idx == len(steps) else (AMBER if u == vis[-1] else (BLUE if in_v else BORDER))
            draw_circle_node(draw, x, y, 42, f"C{u}", bg=bg, border=bd, fg=bd if in_v else TEXT)

        # Right bitmask state panel
        rx = 860
        draw.rounded_rectangle([rx, 210, W - 90, 650], radius=16, fill=SURFACE, outline=BORDER, width=2)
        draw.text((rx + 36, 240), "Bitmask State  dp[mask][last]", font=F_HEAD, fill=TEXT)
        for b_idx, bit in enumerate(mask_str):
            city = 3 - b_idx
            bx = rx + 50 + b_idx * 145
            on = (bit == "1")
            draw_box(draw, bx, 310, 120, 110, bit, f"City {city}",
                     bg=PURPLE_BG if on else SURFACE2, border=PURPLE if on else BORDER, fg=PURPLE if on else MUTED)
        draw.text((rx + 36, 465), f"mask = 0b{mask_str}   last = C{vis[-1]}", font=F_MONO, fill=CYAN)
        draw.text((rx + 36, 525), "Speedup over brute force (N = 20):", font=F_BODY, fill=MUTED)
        draw.text((rx + 36, 570), "O(N!) = 2.4e18  vs  O(N^2 2^N) = 4.2e8", font=F_MONO_SM, fill=GREEN)
        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1500)
    save_gif("dynamic-programming/travelling-salesman/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 15. Subset Sum (Bitmask Enumeration + Pruning)
# ---------------------------------------------------------------------------
def gen_subset_sum():
    arr = [2, 3, 5, 7]
    target = 10
    masks = [
        (0b0011, [2, 3], 5, "skip", "mask = 0011 -> subset {2, 3}, sum = 5 != 10"),
        (0b0110, [3, 5], 8, "skip", "mask = 0110 -> subset {3, 5}, sum = 8 != 10"),
        (0b0111, [2, 3, 5], 10, "match", "mask = 0111 -> subset {2, 3, 5}, sum = 10 == target! MATCH"),
        (0b1010, [3, 7], 10, "match", "mask = 1010 -> subset {3, 7}, sum = 10 == target! MATCH"),
        (0b1100, [5, 7], 12, "prune", "mask = 1100 -> partial sum 12 > 10: PRUNE early (break)!"),
    ]
    frames, durs = [], []
    found = []
    for idx, (m, sub, s, status, cap) in enumerate(masks, 1):
        if status == "match":
            found.append(sub)
        img, draw = make_frame("Subset Sum (Bitmask Enumeration)", "Dynamic Programming", "O(N * 2^N)", idx, len(masks), cap,
                               f"Array = [2, 3, 5, 7]  |  Target K = {target}  |  Matches found: {found}")
        draw.text((130, 185), "Bit j of mask selects arr[j]:", font=F_HEAD, fill=MUTED)
        for j in range(4):
            x = 240 + j * 300
            on = bool(m & (1 << j))
            col = GREEN if (status == "match" and on) else (RED if (status == "prune" and on) else (BLUE if on else BORDER))
            bg = GREEN_BG if (status == "match" and on) else (RED_BG if (status == "prune" and on) else (BLUE_BG if on else SURFACE2))
            draw_box(draw, x, 250, 220, 140, arr[j], f"bit {j} = {1 if on else 0}", bg=bg, border=col, fg=col if on else MUTED)

        # Sum verdict box
        verdict_col = GREEN if status == "match" else (RED if status == "prune" else MUTED)
        verdict_bg = GREEN_BG if status == "match" else (RED_BG if status == "prune" else SURFACE2)
        verdict_txt = f"Subset {sub}   ->   Sum = {s}   ({'MATCH!' if status == 'match' else ('PRUNED (>10)' if status == 'prune' else '!= 10')})"
        draw_box(draw, 240, 460, 1120, 100, verdict_txt, bg=verdict_bg, border=verdict_col, fg=verdict_col, font=F_MONO)
        draw.text((240, 610), f"Collected Matching Subsets:  {found if found else '[]'}", font=F_MONO, fill=GREEN if found else MUTED)
        frames.append(img)
        durs.append(2400 if idx == len(masks) else 1500)
    save_gif("dynamic-programming/subset-sum/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 16. KMP Pattern Matching (Prefix Function / LPS)
# ---------------------------------------------------------------------------
def gen_kmp():
    text = "ABABCABABA"
    pat = "ABABA"
    pi = [0, 0, 1, 2, 3]
    steps = [
        (0, 4, "mismatch", "Align pattern at index 0: 'ABAB' matches, but text[4]='C' != pat[4]='A'!", "Naive search resets i to 1. KMP checks pi[3] = 2 instead!"),
        (2, 2, "jump", "Jump j = pi[3] = 2: prefix 'AB' aligns immediately with matched suffix 'AB'!", "Text pointer i=4 NEVER moves backwards!"),
        (5, 0, "scan", "text[4]='C' != 'A', shift past 'C' -> restart at index 5", "Now matching from text[5] = 'A'"),
        (5, 5, "match", "Matched all 5 chars 'ABABA' at index 5 -> FULL MATCH FOUND!", "Total comparisons <= 2N -> Guaranteed O(N + M) time!"),
    ]
    frames, durs = [], []
    for idx, (shift, matched_len, mode, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Knuth-Morris-Pratt (KMP) Pattern Matching", "Strings", "O(N + M)", idx, len(steps), cap, form)
        bw = 112
        ox = 250
        # Text row
        draw.text((100, 200), "Text:", font=F_HEAD, fill=MUTED)
        for i, ch in enumerate(text):
            x = ox + i * (bw + 8)
            in_m = (shift <= i < shift + matched_len)
            is_bad = (mode == "mismatch" and i == 4)
            bg = RED_BG if is_bad else (GREEN_BG if in_m else SURFACE2)
            bd = RED if is_bad else (GREEN if in_m else BORDER)
            draw_box(draw, x, 190, bw, 92, ch, f"i={i}", bg=bg, border=bd, fg=bd if (in_m or is_bad) else TEXT)

        # Pattern row shifted by `shift`
        draw.text((100, 345), "Pat:", font=F_HEAD, fill=MUTED)
        for j, ch in enumerate(pat):
            x = ox + (shift + j) * (bw + 8)
            in_m = (j < matched_len)
            is_bad = (mode == "mismatch" and j == 4)
            bg = RED_BG if is_bad else (GREEN_BG if in_m else (PURPLE_BG if mode == "jump" and j == 2 else SURFACE2))
            bd = RED if is_bad else (GREEN if in_m else (PURPLE if mode == "jump" and j == 2 else BORDER))
            draw_box(draw, x, 335, bw, 92, ch, f"j={j}", bg=bg, border=bd, fg=bd if (in_m or is_bad) else TEXT)

        # LPS / pi table
        draw.text((100, 515), "Prefix Function pi[] for 'ABABA':", font=F_HEAD, fill=MUTED)
        for j, val in enumerate(pi):
            x = ox + j * (bw + 8)
            hi = (mode in ("mismatch", "jump") and j == 3)
            draw_box(draw, x, 565, bw, 92, val, f"pi[{j}]",
                     bg=AMBER_BG if hi else SURFACE2, border=AMBER if hi else BORDER, fg=AMBER if hi else CYAN)

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("strings-and-search/kmp-pattern-matching/animation.gif", frames, durs)


# ---------------------------------------------------------------------------
# 17. Matrix Median (Binary Search on Answer)
# ---------------------------------------------------------------------------
def gen_matrix_median():
    mat = [[1, 3, 5], [2, 6, 9], [3, 6, 9]]  # 3x3, required = 5, median = 5
    steps = [
        (1, 9, 5, [3, 1, 1], "Search range [lo=1, hi=9], mid = 5  |  Required count <= mid is (9+1)/2 = 5", "upper_bound per row: 3 + 1 + 1 = 5 >= 5 -> hi = 5"),
        (1, 5, 3, [2, 1, 1], "Narrow to [lo=1, hi=5], mid = 3  |  Count elements <= 3 in each row", "upper_bound per row: 2 + 1 + 1 = 4 < 5 -> lo = mid + 1 = 4"),
        (4, 5, 4, [2, 1, 1], "Narrow to [lo=4, hi=5], mid = 4  |  Count elements <= 4 in each row", "upper_bound per row: 2 + 1 + 1 = 4 < 5 -> lo = mid + 1 = 5"),
        (5, 5, 5, [3, 1, 1], "lo == hi == 5! Loop exits -> Matrix Median = 5 (guaranteed in matrix)!", "Zero sorting needed — O(R * log C * log(max - min)) time, O(1) space"),
    ]
    frames, durs = [], []
    for idx, (lo, hi, mid, counts, cap, form) in enumerate(steps, 1):
        img, draw = make_frame("Matrix Median (Binary Search on Answer)", "Binary Search", "O(R log C log V)", idx, len(steps), cap, form)
        cell = 110
        ox, oy = 180, 230
        draw.text((ox, 175), "Row-Sorted Matrix (3 x 3):", font=F_HEAD, fill=MUTED)
        for r in range(3):
            for c in range(3):
                x, y = ox + c * cell, oy + r * cell
                le = (mat[r][c] <= mid)
                is_ans = (idx == len(steps) and mat[r][c] == 5)
                bg = GREEN_BG if is_ans else (BLUE_BG if le else SURFACE2)
                bd = GREEN if is_ans else (BLUE if le else BORDER)
                draw_box(draw, x + 5, y + 5, cell - 10, cell - 10, mat[r][c], bg=bg, border=bd, fg=bd if (le or is_ans) else MUTED)
            # Per-row upper_bound badge
            draw_pill(draw, ox + 3 * cell + 28, oy + r * cell + 26, f"<= {mid}: {counts[r]}", F_MONO_SM, BLUE_BG, BLUE)

        # Right side binary search number line [1..9]
        rx = 810
        draw.rounded_rectangle([rx, 230, W - 90, 560], radius=16, fill=SURFACE, outline=BORDER, width=2)
        draw.text((rx + 36, 260), "Value Space Binary Search [1 .. 9]", font=F_HEAD, fill=TEXT)
        for v in range(1, 10):
            vx = rx + 42 + (v - 1) * 76
            in_r = (lo <= v <= hi)
            is_mid = (v == mid)
            bg = GREEN_BG if (idx == len(steps) and is_mid) else (AMBER_BG if is_mid else (BLUE_BG if in_r else BG))
            bd = GREEN if (idx == len(steps) and is_mid) else (AMBER if is_mid else (BLUE if in_r else BORDER))
            draw_box(draw, vx, 340, 64, 72, v, bg=bg, border=bd, fg=bd if (in_r or is_mid) else MUTED, font=F_MONO)
        total = sum(counts)
        draw.text((rx + 36, 452), f"lo = {lo}    mid = {mid}    hi = {hi}", font=F_MONO, fill=AMBER)
        draw.text((rx + 36, 502), f"Total <= {mid} : {total}   (required >= 5)", font=F_MONO, fill=GREEN if total >= 5 else RED)

        frames.append(img)
        durs.append(2400 if idx == len(steps) else 1600)
    save_gif("strings-and-search/matrix-median/animation.gif", frames, durs)


def main():
    generators = [
        gen_bit_1d,
        gen_bit_2d,
        gen_segment_tree,
        gen_trie,
        gen_bellman_ford,
        gen_floyd_warshall,
        gen_dag_sp,
        gen_tree_diameter,
        gen_binary_lifting,
        gen_lca,
        gen_knapsack,
        gen_coin_change,
        gen_lcs,
        gen_tsp,
        gen_subset_sum,
        gen_kmp,
        gen_matrix_median,
    ]
    for fn in generators:
        fn()
    print(f"Successfully generated all {len(generators)} algorithm GIFs!")


if __name__ == "__main__":
    main()
