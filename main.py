"""The Cat Clearly Did Not Knock Over That Mug - Deadpan Slapstick Comedy 1024x1024 PNG Generator"""

import os
import struct
import zlib
import math

W, H = 1024, 1024

def create_image():
    # Initialize pixel buffer: W * H * 3 bytes (RGB)
    img_data = bytearray(W * H * 3)

    def set_pixel(x, y, r, g, b, a=255):
        if 0 <= x < W and 0 <= y < H:
            idx = (y * W + x) * 3
            if a == 255:
                img_data[idx] = r
                img_data[idx+1] = g
                img_data[idx+2] = b
            else:
                fa = a / 255.0
                inv = 1.0 - fa
                img_data[idx] = int(img_data[idx] * inv + r * fa)
                img_data[idx+1] = int(img_data[idx+1] * inv + g * fa)
                img_data[idx+2] = int(img_data[idx+2] * inv + b * fa)

    def fill_rect(x0, y0, x1, y1, r, g, b):
        x_min = max(0, min(int(x0), int(x1)))
        x_max = min(W, max(int(x0), int(x1)))
        y_min = max(0, min(int(y0), int(y1)))
        y_max = min(H, max(int(y0), int(y1)))
        for y in range(y_min, y_max):
            row_idx = y * W * 3
            for x in range(x_min, x_max):
                idx = row_idx + x * 3
                img_data[idx] = r
                img_data[idx+1] = g
                img_data[idx+2] = b

    def fill_circle(cx, cy, radius, r, g, b):
        cx, cy, radius = int(cx), int(cy), int(radius)
        x_min = max(0, cx - radius)
        x_max = min(W, cx + radius + 1)
        y_min = max(0, cy - radius)
        y_max = min(H, cy + radius + 1)
        rsq = radius * radius
        for y in range(y_min, y_max):
            dy = y - cy
            dy2 = dy * dy
            row_idx = y * W * 3
            for x in range(x_min, x_max):
                dx = x - cx
                if dx*dx + dy2 <= rsq:
                    idx = row_idx + x * 3
                    img_data[idx] = r
                    img_data[idx+1] = g
                    img_data[idx+2] = b

    def fill_ellipse(cx, cy, rx, ry, r, g, b):
        cx, cy, rx, ry = int(cx), int(cy), max(1, int(rx)), max(1, int(ry))
        x_min = max(0, cx - rx)
        x_max = min(W, cx + rx + 1)
        y_min = max(0, cy - ry)
        y_max = min(H, cy + ry + 1)
        rx2, ry2 = rx * rx, ry * ry
        for y in range(y_min, y_max):
            dy = y - cy
            row_idx = y * W * 3
            for x in range(x_min, x_max):
                dx = x - cx
                if (dx * dx * ry2 + dy * dy * rx2) <= rx2 * ry2:
                    idx = row_idx + x * 3
                    img_data[idx] = r
                    img_data[idx+1] = g
                    img_data[idx+2] = b

    def fill_poly(points, r, g, b):
        if not points:
            return
        min_y = max(0, min(int(p[1]) for p in points))
        max_y = min(H, max(int(p[1]) for p in points) + 1)
        n = len(points)
        for y in range(min_y, max_y):
            nodes = []
            j = n - 1
            for i in range(n):
                xi, yi = points[i]
                xj, yj = points[j]
                if (yi < y and yj >= y) or (yj < y and yi >= y):
                    if yj != yi:
                        nodes.append(int(xi + (y - yi) / (yj - yi) * (xj - xi)))
                j = i
            nodes.sort()
            row_idx = y * W * 3
            for i in range(0, len(nodes), 2):
                if i + 1 < len(nodes):
                    x_start = max(0, nodes[i])
                    x_end = min(W, nodes[i+1])
                    for x in range(x_start, x_end):
                        idx = row_idx + x * 3
                        img_data[idx] = r
                        img_data[idx+1] = g
                        img_data[idx+2] = b

    def draw_thick_line(x0, y0, x1, y1, thickness, r, g, b):
        steps = int(max(abs(x1 - x0), abs(y1 - y0))) * 2
        if steps == 0:
            fill_circle(x0, y0, thickness / 2, r, g, b)
            return
        for s in range(steps + 1):
            t = s / steps
            x = x0 + (x1 - x0) * t
            y = y0 + (y1 - y0) * t
            fill_circle(x, y, thickness / 2, r, g, b)

    def draw_ink_line(x0, y0, x1, y1, thickness=3):
        draw_thick_line(x0, y0, x1, y1, thickness, 32, 24, 20)

    def draw_ink_circle(cx, cy, radius):
        fill_circle(cx, cy, radius + 3, 32, 24, 20)

    def draw_ink_ellipse(cx, cy, rx, ry):
        fill_ellipse(cx, cy, rx + 3, ry + 3, 32, 24, 20)

    def draw_ink_poly(points):
        if not points:
            return
        n = len(points)
        cx = sum(p[0] for p in points) / n
        cy = sum(p[1] for p in points) / n
        out_pts = []
        for px, py in points:
            dx, dy = px - cx, py - cy
            dist = math.hypot(dx, dy)
            if dist > 0:
                out_pts.append((px + dx / dist * 4.0, py + dy / dist * 4.0))
            else:
                out_pts.append((px, py))
        fill_poly(out_pts, 32, 24, 20)

    # ==================== 1. REAR WALL & SUNNY WINDOW ====================
    # Base cozy sage wall (y: 0 to 540) with rich warm gradient
    for y in range(540):
        shade = int(145 + (y / 540) * 12)
        for x in range(W):
            set_pixel(x, y, shade - 10, shade + 15, shade - 5)

    # Bright, cheerful morning sunlight beam cast across wall
    for y in range(540):
        x_left = 540 - (540 - 380) * (y / 540)
        for x in range(int(x_left), 1024):
            idx = (y * W + x) * 3
            img_data[idx] = min(255, img_data[idx] + 70)
            img_data[idx+1] = min(255, img_data[idx+1] + 55)
            img_data[idx+2] = min(255, img_data[idx+2] + 20)

    # ==================== 2. TABLETOP SURFACE & WOOD GRAIN ====================
    # Warm rich wooden tabletop (y: 540 to 980)
    for y in range(540, 980):
        base_r = int(190 - (y - 540) * 0.04)
        base_g = int(135 - (y - 540) * 0.03)
        base_b = int(90 - (y - 540) * 0.02)
        for x in range(W):
            grain = int(math.sin(x * 0.018 + y * 0.004) * 8)
            set_pixel(x, y, max(0, base_r + grain), max(0, base_g + grain), max(0, base_b + grain))

    # Table front edge drop-off (y: 980 to 1024) with bold contrast
    fill_rect(0, 980, W, 1024, 105, 65, 40)
    fill_rect(0, 980, W, 988, 150, 100, 65) # Highlight lip
    draw_ink_line(0, 980, W, 980, 5)

    # Clean architectural horizon line separating wall and table
    draw_ink_line(0, 540, W, 540, 6)

    # ==================== 3. COFFEE PUDDLE, DRIPS & STEAM ====================
    # Spilled espresso puddle near right edge with dramatic pooling
    draw_ink_ellipse(810, 810, 160, 95)
    draw_ink_ellipse(700, 840, 100, 55)
    fill_ellipse(810, 810, 160, 95, 45, 22, 10)
    fill_ellipse(700, 840, 100, 55, 45, 22, 10)
    
    # Glossy liquid sheen highlights
    fill_ellipse(775, 785, 75, 38, 70, 38, 18)
    fill_ellipse(750, 778, 35, 14, 110, 60, 30)

    # Coffee drips cascading over the table front lip
    drip_xs = [730, 785, 840, 880]
    for dx in drip_xs:
        draw_thick_line(dx, 980, dx + (dx%3-1)*5, 1022, 14, 45, 22, 10)
        set_pixel(dx - 2, 998, 90, 50, 22)

    # Gentle rising steam wisps from the fresh hot coffee spill
    for i in range(3):
        sx = 740 + i * 50
        for sy_pt in range(6):
            py = 670 - sy_pt * 24
            px = sx + int(math.sin(py * 0.035 + i * 1.5) * 14)
            draw_thick_line(px, py, px + 6, py - 18, 5, 240, 240, 245)

    # ==================== 4. THE TIPPED MUG (CRIME PROP) ====================
    # Vibrant mustard yellow ceramic mug, tipped sideways near x: 890, y: 710
    mug_cx, mug_cy = 890, 705
    draw_ink_ellipse(mug_cx, mug_cy, 65, 55)
    fill_ellipse(mug_cx, mug_cy, 65, 55, 235, 175, 35)
    
    # Mug barrel
    mug_poly = [
        (835, 650), (960, 630), (980, 760), (855, 780)
    ]
    draw_ink_poly(mug_poly)
    fill_poly(mug_poly, 235, 175, 35)
    # Highlight reflection along top cylinder curve
    fill_ellipse(910, 675, 38, 22, 255, 215, 80)

    # Open rim facing left (where the coffee magically exited)
    draw_ink_ellipse(835, 715, 26, 48)
    fill_ellipse(835, 715, 26, 48, 175, 125, 25)
    # Hollow interior cavity showing coffee source
    fill_ellipse(842, 715, 18, 34, 45, 22, 10)

    # Mug handle facing right
    handle_poly = [(940, 635), (990, 615), (1015, 690), (960, 710)]
    draw_ink_poly(handle_poly)
    fill_poly(handle_poly, 210, 150, 30)
    fill_ellipse(975, 660, 14, 20, 180, 130, 75)

    # ==================== 5. THE CULPRIT: INNOCENT PLUMP CAT ====================
    # Centered nicely on left: x ~ 400 to 600, y ~ 460 to 950
    cat_cx, cat_cy = 500, 735

    # Polite tail curled snugly around base
    tail_pts = [(370, 920), (315, 910), (285, 865), (275, 800), (310, 770), (340, 805), (350, 855), (380, 900)]
    draw_ink_poly(tail_pts)
    fill_poly(tail_pts, 215, 110, 45) # Rich ginger coat

    # Plump cat body / torso (tuxedo/ginger-white silhouette)
    draw_ink_ellipse(cat_cx, cat_cy + 65, 115, 145)
    fill_ellipse(cat_cx, cat_cy + 65, 115, 145, 215, 110, 45)

    # Pristine cream/white chest & belly patch
    fill_ellipse(cat_cx, cat_cy + 75, 75, 115, 248, 245, 235)

    # Neatly tucked front paws sitting serenely side-by-side at puddle edge
    paw_y = 925
    draw_ink_circle(cat_cx - 38, paw_y, 30)
    fill_circle(cat_cx - 38, paw_y, 30, 248, 245, 235)
    draw_ink_circle(cat_cx + 38, paw_y, 30)
    fill_circle(cat_cx + 38, paw_y, 30, 248, 245, 235)
    # Delicate toe demarcation lines
    draw_ink_line(cat_cx - 48, paw_y + 16, cat_cx - 28, paw_y + 16, 2)
    draw_ink_line(cat_cx + 28, paw_y + 16, cat_cx + 48, paw_y + 16, 2)

    # Shoulders and neck ruff
    fill_ellipse(cat_cx, cat_cy - 15, 90, 65, 215, 110, 45)
    fill_ellipse(cat_cx, cat_cy - 5, 55, 48, 248, 245, 235)

    # Cat Head (Large round dome for maximum comical innocence)
    head_cx, head_cy = 500, 530
    draw_ink_circle(head_cx, head_cy, 100)
    fill_circle(head_cx, head_cy, 100, 215, 110, 45)

    # White facial blaze / muzzle
    fill_circle(500, 540, 50, 248, 245, 235)
    fill_poly([(440, 520), (560, 520), (500, 620)], 248, 245, 235)

    # Perky triangular ears
    left_ear = [(405, 460), (380, 355), (465, 420)]
    right_ear = [(595, 460), (620, 355), (535, 420)]
    draw_ink_poly(left_ear)
    fill_poly(left_ear, 215, 110, 45)
    draw_ink_poly(right_ear)
    fill_poly(right_ear, 215, 110, 45)
    # Inner pink ears
    fill_poly([(415, 445), (398, 380), (452, 422)], 240, 155, 155)
    fill_poly([(585, 445), (602, 380), (570, 422)], 240, 155, 155)

    # Huge, round, serene emerald eyes looking straight upward with absolute innocence
    eye_y = 515
    eye_rx, eye_ry = 24, 28
    
    # Left Eye
    draw_ink_ellipse(440, eye_y, eye_rx, eye_ry)
    fill_ellipse(440, eye_y, eye_rx, eye_ry, 75, 185, 105)
    fill_circle(440, eye_y, 14, 20, 35, 25) # Pupil
    # Sparkly multi-catchlights for ultimate big-eyed wonder
    fill_circle(432, eye_y - 7, 7, 255, 255, 255)
    fill_circle(448, eye_y + 7, 3, 255, 255, 255)

    # Right Eye
    draw_ink_ellipse(560, eye_y, eye_rx, eye_ry)
    fill_ellipse(560, eye_y, eye_rx, eye_ry, 75, 185, 105)
    fill_circle(560, eye_y, 14, 20, 35, 25) # Pupil
    fill_circle(552, eye_y - 7, 7, 255, 255, 255)
    fill_circle(568, eye_y + 7, 3, 255, 255, 255)

    # Tiny pink triangle nose
    nose_poly = [(490, 560), (510, 560), (500, 574)]
    fill_poly(nose_poly, 235, 135, 135)
    draw_ink_poly(nose_poly)

    # Deadpan innocent "3" smile
    draw_ink_line(500, 574, 500, 588, 2)
    draw_thick_line(500, 588, 478, 602, 3, 32, 24, 20)
    draw_thick_line(500, 588, 522, 602, 3, 32, 24, 20)

    # Whisker pads with fine dots and jaunty whiskers
    for wy in [568, 582]:
        draw_ink_circle(465, wy, 2)
        draw_ink_circle(535, wy, 2)
    draw_ink_line(455, 568, 365, 555, 2)
    draw_ink_line(455, 580, 360, 592, 2)
    draw_ink_line(545, 568, 635, 555, 2)
    draw_ink_line(545, 580, 640, 592, 2)

    # Expressive arched eyebrows reinforcing total innocence ("Gravity did it")
    draw_ink_line(420, 472, 465, 465, 3)
    draw_ink_line(535, 465, 580, 472, 3)

    return img_data

def save_png(filename, img_data):
    def chunk(ftype, data):
        return struct.pack(">I", len(data)) + ftype + data + struct.pack(">I", zlib.crc32(ftype + data) & 0xFFFFFFFF)

    raw_rows = bytearray()
    row_size = W * 3
    for y in range(H):
        raw_rows.append(0) # filter byte: None
        start = y * row_size
        raw_rows.extend(img_data[start:start + row_size])

    compressed = zlib.compress(raw_rows, 9)

    png_bytes = bytearray(b'\x89PNG\r\n\x1a\n')
    png_bytes.extend(chunk(b'IHDR', struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)))
    png_bytes.extend(chunk(b'IDAT', compressed))
    png_bytes.extend(chunk(b'IEND', b''))

    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "wb") as f:
        f.write(png_bytes)

def main():
    img_data = create_image()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(output_dir, "entry.png")
    try:
        save_png(out_path, img_data)
    except OSError:
        out_path = "entry.png"
        save_png(out_path, img_data)

if __name__ == "__main__":
    main()
