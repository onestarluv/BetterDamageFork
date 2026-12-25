"""추가 데미지 스킨 20종(아래 NEW)의 숫자 그림과 쿠폰 아이콘.

    py tools/gen_skins.py             스킨 PNG(320x32) + 쿠폰 아이콘(16x16, 숫자 7)을 저장소에 쓴다
    py tools/gen_skins.py --preview <png>   모든 스킨을 나란히 놓은 미리보기만 그린다

숫자 한 칸은 도트 16x16이고 기존 스킨처럼 2배로 키워 저장한다. 글자 모양은 스킨마다 아래에 손으로 찍은 것,
색은 26.3 바닐라 텍스처(cherry_planks, pink_petals, amethyst_cluster, bee, bamboo_stalk, red_wool, sweet_berries 등)에서 뽑은 것이다.
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SKINS = ROOT / "core/src/main/resources/default/assets/skins"
ICONS = ROOT / "nexo-pack/pack/assets/minecraft/textures/damage_skin"
NAMES = [("breeze", "브리즈"), ("default", "기본"), ("halloween", "할로윈"), ("heart", "하트"), ("korean", "한글"),
         ("pumpkin", "호박"), ("sculk", "스컬크"), ("soul", "영혼"), ("tiger", "호랑이")]
NEW = [("cherry", "벚꽃"), ("amethyst", "자수정"), ("bee", "꿀벌"), ("bamboo", "대나무"), ("christmas", "크리스마스"),
       ("mushroom", "버섯"), ("bone", "뼈"), ("lava", "용암"), ("redstone", "레드스톤"), ("rainbow", "무지개"),
       ("gold", "황금"), ("wave", "파도"), ("sheep", "양"), ("panda", "판다"), ("watermelon", "수박"),
       ("starry", "별밤"), ("cake", "케이크"), ("tnt", "다이너마이트"), ("neon", "네온"), ("stonebrick", "돌벽돌")]


def glyphs(text):
    """빈 줄로 나눈 숫자 0~9. '9'는 비워 두면 6을 돌려서 쓴다."""
    out = [block.split("\n") for block in text.strip("\n").split("\n\n")]
    if len(out) == 9:
        out.append([row[::-1] for row in reversed(out[6])])
    assert len(out) == 10
    return out


def body(rows, y0=2):
    """글자 모양의 (x, y) 집합. 칸 가운데에 놓는다."""
    width = max(map(len, rows))
    x0 = (16 - width) // 2
    return {(x0 + x, y0 + y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == "#"}


def outlined(pixels, color):
    """pixels 둘레(대각선 제외)에 외곽선."""
    out = {}
    for x, y in pixels:
        for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if p not in pixels:
                out[p] = color
    out.update(pixels)
    return out


def stamp(cell, x, y, rows, colors, line=None):
    """작은 장식을 (x, y)에 얹는다."""
    art = {(x + i, y + j): colors[c] for j, row in enumerate(rows) for i, c in enumerate(row) if c != "."}
    cell.update(outlined(art, line) if line else art)


# ── 벚꽃: 벚나무 판자색 나뭇가지에 꽃 ─────────────────────────────────────────
CHERRY = glyphs("""
..####...
.######..
###..###.
##....##.
##....###
##.....##
##.....##
###....##
.##....##
.###..###
..######.
...####..

...##.
..###.
.####.
###.#.
...##.
...##.
..###.
..##..
..##..
..###.
...##.
...##.

..####...
.######..
###..###.
##....##.
......##.
.....###.
....###..
...###...
..###....
.###.....
#########
.########

.#####...
#######..
.....###.
......##.
.....###.
..#####..
..######.
.....###.
......##.
##...###.
#######..
.#####...

....##...
...###...
...##....
..###....
..##.##..
.###.##..
.##..##..
#########
########.
.....##..
.....###.
......##.

.#######.
.#######.
.##......
###......
######...
#######..
....####.
......##.
......##.
##...###.
#######..
.#####...

....###..
...###...
..###....
.###.....
.##......
######...
########.
##....###
##.....##
###...###
.#######.
..####...

########.
#########
......###
......##.
.....###.
.....##..
....###..
....##...
...###...
...##....
..###....
..##.....

..####...
.######..
##...##..
##...##..
.#####...
..#####..
.###.###.
##....##.
##.....##
###...###
.#######.
..#####..
""")
FLOWER = [".p.", "pyw", ".w."]
BLOSSOM = ["pw.", "wyp", ".pw"]
PETAL = ["pw"]
# 숫자마다 (모양, x, y): 가지가 굽는 곳과 끝에 핀다
FLOWERS = [
    [(BLOSSOM, 10, 1), (FLOWER, 2, 10)], [(BLOSSOM, 9, 1), (FLOWER, 5, 11)], [(BLOSSOM, 2, 2), (FLOWER, 11, 10)],
    [(BLOSSOM, 10, 1), (FLOWER, 2, 11)], [(BLOSSOM, 8, 1), (FLOWER, 2, 9)], [(BLOSSOM, 10, 1), (FLOWER, 2, 11)],
    [(BLOSSOM, 10, 1), (FLOWER, 2, 8)], [(BLOSSOM, 10, 1), (FLOWER, 4, 11)], [(BLOSSOM, 9, 1), (FLOWER, 2, 11)],
    [(BLOSSOM, 10, 1), (FLOWER, 4, 11)]]


def cherry(digit):
    shape = body(CHERRY[digit])
    cell = {}
    for x, y in shape:
        if (x, y - 1) not in shape or (x - 1, y) not in shape and (x, y + 1) in shape:
            cell[x, y] = "fbe6e0"
        elif (x, y + 1) not in shape:
            cell[x, y] = "cd8580"
        else:
            cell[x, y] = "eab9b2"
    cell = outlined(cell, "462c39")
    for art, x, y in FLOWERS[digit]:
        stamp(cell, x, y, art, {"p": "f396cd", "w": "f5daef", "y": "ffe47f"}, "99365f")
    return cell


# ── 자수정: 끝이 뾰족한 결정 ─────────────────────────────────────────────────
AMETHYST = glyphs("""
...###...
..#####..
.#######.
####.####
###...###
###...###
###...###
###...###
####.####
.#######.
..#####..
...###...

...##.
..###.
.####.
#####.
..###.
..###.
..###.
..###.
..###.
..###.
..##..
..#...

..####...
.#######.
####.####
##....###
.....####
....####.
...####..
..####...
.####....
#########
########.
#######..

#######..
########.
#########
.....###.
....###..
...#####.
....#####
......###
#....####
########.
.######..
..###....

....###..
...####..
..#####..
.#####...
.###.###.
###..###.
#########
########.
.....###.
.....###.
.....##..
.....#...

..#######
.########
.#######.
###......
######...
########.
...######
.....####
#....####
########.
######...
.###.....

.....##..
....###..
...###...
..###....
.######..
########.
####.####
###...###
####.####
.#######.
..#####..
...###...

#########
.########
..#######
.....####
.....###.
....####.
....###..
...####..
...###...
..####...
..###....
..#......

...###...
..#####..
.###.###.
.###.###.
..#####..
..#####..
.#######.
####.####
###...###
####.####
.#######.
...###...
""")
# 몸에서 비스듬히 자란 작은 결정: (방향, 뿌리 x, 뿌리 y)
SPIKE_R, SPIKE_L = ["..w", ".wv", "wv."], ["w..", "vw.", ".vw"]
SPIKES = [[(SPIKE_R, 11, 2)], [(SPIKE_R, 9, 5)], [(SPIKE_R, 11, 2)], [(SPIKE_R, 11, 1)], [(SPIKE_R, 10, 2)],
          [(SPIKE_L, 2, 5)], [(SPIKE_L, 2, 5)], [], [(SPIKE_R, 10, 1)], [(SPIKE_R, 11, 2)]]


def amethyst(digit):
    shape = body(AMETHYST[digit])
    cell = {}
    for x, y in shape:
        # 획마다 왼쪽 면은 밝고 오른쪽 면은 어둡다. 결정면 경계는 비스듬히 꺾인다.
        left = 0
        while (x - left - 1, y) in shape:
            left += 1
        right = 0
        while (x + right + 1, y) in shape:
            right += 1
        if left + right > 4:                      # 가로획: 위 면 / 아래 면
            up = (x, y - 1) not in shape
            down = (x, y + 1) not in shape
            tone = 0 if up else 3 if down else 1 + (x + y) // 3 % 2
        else:
            tone = 0 if left == 0 else 3 if right == 0 else 1 + (y // 3) % 2
        cell[x, y] = ("cfa0f3", "a678f1", "8d6acc", "64479e")[tone]
    for x, y in shape:                            # 모서리에서 반짝이는 면
        if (x, y - 1) not in shape and (x - 1, y) not in shape:
            cell[x, y] = "fecbe6"
    edge = outlined(cell, "3b2460")
    for art, x, y in SPIKES[digit]:
        stamp(edge, x, y, art, {"w": "fecbe6", "v": "a678f1"}, "3b2460")
    edge.update(cell)
    return edge


# ── 꿀벌: 통통한 노란 몸에 갈색 줄, 날개와 더듬이 ───────────────────────────────
BEE = glyphs("""
..######..
.########.
##########
####..####
####..####
####..####
####..####
####..####
####..####
##########
.########.
..######..

..####.
.#####.
######.
######.
..####.
..####.
..####.
..####.
..####.
..####.
..####.
...##..

..######..
.########.
##########
####..####
.##...####
.....#####
....#####.
...#####..
..#####...
.#########
##########
.########.

..######..
.########.
##########
.##...####
.....####.
...#####..
...######.
......####
.##...####
##########
.########.
..######..

.....####.
....#####.
...######.
..#######.
.########.
####.####.
###..####.
##########
##########
.#########
.....####.
......##..

.########.
##########
#########.
####......
########..
#########.
##########
......####
.##...####
##########
.########.
..#####...

...#####..
..######..
.#####....
#####.....
####......
########..
#########.
####..####
####..####
##########
.########.
..######..

.########.
##########
##########
.#########
.....####.
.....####.
....####..
....####..
...####...
...####...
...####...
....##....

..######..
.########.
####..####
####..####
.########.
..######..
.########.
####..####
####..####
##########
.########.
..######..
""")


def bee(digit):
    shape = body(BEE[digit], 3)
    cell = {}
    for x, y in shape:
        if y in (7, 11):
            color = "6b3420" if (x - 1, y) in shape else "965324"
        elif (x, y - 1) not in shape or ((x - 1, y) not in shape and y < 11):
            color = "ffe9a0" if y < 5 else "fed668"
        elif (x, y + 1) not in shape or (x + 1, y) not in shape:
            color = "d99a2b"
        else:
            color = "fed668" if y < 7 else "edc343"
        cell[x, y] = color
    cell = outlined(cell, "43241b")
    top = min(x for x, y in shape if y == 3)
    for x in (top, top + 3):                      # 눈과 끝이 노란 더듬이
        if {(x, 4), (x + 1, 4), (x + 2, 4), (x + 1, 5)} <= shape:
            cell[x + 1, 4] = "16100e"
        cell[x, 1], cell[x, 2] = "edc343", "43241b"
    x = max(x for x, y in shape if y < 7)         # 오른쪽 위의 날개
    stamp(cell, x - 1, 1, [".www", "wwwb", "wwb."], {"w": "f7fdfd", "b": "b4dbe8"}, "5b7f96")
    return cell


# ── 대나무: 마디 있는 대를 엮은 숫자, 끝에 잎 ──────────────────────────────────
# V x y0 y1 = 세로 대, H y x0 x1 = 가로 대 (두께 2, 왼쪽 위가 0,0)
BAMBOO = [
    [("H", 0, 1, 7), ("H", 10, 1, 7), ("V", 0, 0, 11), ("V", 7, 0, 11)],
    [("H", 2, 1, 3), ("V", 4, 0, 11)],
    [("H", 0, 0, 7), ("V", 7, 0, 6), ("H", 5, 1, 7), ("V", 0, 5, 11), ("H", 10, 1, 8)],
    [("H", 0, 0, 7), ("H", 5, 2, 7), ("H", 10, 0, 7), ("V", 7, 0, 11)],
    [("V", 0, 0, 7), ("H", 6, 1, 8), ("V", 6, 0, 11)],
    [("H", 0, 1, 8), ("V", 0, 0, 6), ("H", 5, 1, 7), ("V", 7, 5, 11), ("H", 10, 0, 7)],
    [("H", 0, 1, 8), ("H", 5, 1, 7), ("H", 10, 1, 7), ("V", 0, 0, 11), ("V", 7, 5, 11)],
    [("H", 0, 0, 7), ("V", 7, 0, 11)],
    [("H", 0, 1, 7), ("H", 5, 1, 7), ("H", 10, 1, 7), ("V", 0, 0, 11), ("V", 7, 0, 11)],
    [("H", 0, 1, 7), ("H", 5, 1, 7), ("H", 10, 0, 7), ("V", 0, 0, 6), ("V", 7, 0, 11)]]
LEAF_R = ["..gg", "ggd.", "d..."]
LEAF_L = ["gg..", ".dgg", "...d"]
LEAVES = [[(LEAF_R, 11, 0)], [(LEAF_R, 10, 2)], [(LEAF_R, 11, 0)], [(LEAF_R, 11, 0)], [(LEAF_R, 10, 0)], [(LEAF_R, 11, 0)],
          [(LEAF_L, 0, 1)], [(LEAF_R, 11, 0)], [(LEAF_R, 11, 0)], [(LEAF_R, 11, 0)]]


def bamboo(digit):
    x0, y0 = (4 if digit == 1 else 3), 2
    cell = {}
    for kind, a, b, c in BAMBOO[digit]:
        for t in range(b, c + 1):
            node = (t - b) % 5 == 4 and t != c   # 마디
            for side in (0, 1):
                p = (x0 + a + side, y0 + t) if kind == "V" else (x0 + t, y0 + a + side)
                cell[p] = ("3d6317" if side else "538209") if node else ("79a842" if side else "b6e070")
    cell = outlined(cell, "24400f")
    for art, x, y in LEAVES[digit]:
        stamp(cell, x, y, art, {"g": "67a124", "d": "528919"}, "24400f")
    return cell


# ── 크리스마스: 지팡이 사탕에 호랑가시나무 ─────────────────────────────────────
CANDY = glyphs("""
..#####..
.#######.
###...###
###...###
###...###
###...###
###...###
###...###
###...###
###...###
.#######.
..#####..

..####.
.######
###.###
##..###
....###
....###
....###
....###
....###
....###
....###
.....#.

..#####..
.#######.
###...###
##....###
......###
.....###.
....###..
...###...
..###....
.###.....
#########
#########

..#####..
.#######.
###...###
......###
.....###.
...####..
.....###.
......###
###...###
###...###
.#######.
..#####..

.....###.
....####.
...#####.
..######.
.###.###.
###..###.
#########
#########
.....###.
.....###.
.....###.
......#..

########.
########.
###......
###......
#######..
########.
.....####
......###
###...###
###...###
.#######.
..#####..

...####..
..#####..
.###.....
###......
#######..
########.
###..####
###...###
###...###
###...###
.#######.
..#####..

#########
#########
......###
......###
.....###.
.....###.
....###..
....###..
...###...
...###...
...###...
....#....

..#####..
.#######.
###...###
###...###
.#######.
..#####..
.#######.
###...###
###...###
###...###
.#######.
..#####..
""")
HOLLY = [(9, 1), (9, 2), (9, 11), (9, 1), (9, 1), (9, 1), (1, 1), (9, 1), (9, 1), (9, 1)]


def christmas(digit):
    shape = body(CANDY[digit])
    cell = {}
    for x, y in shape:
        red = (x + y) % 6 < 3
        shade = (x, y + 1) not in shape or (x + 1, y) not in shape
        light = (x, y - 1) not in shape
        cell[x, y] = ("8e2020" if shade else "e0473c" if light else "b8342c") if red else ("d5dde8" if shade else "ffffff")
    cell = outlined(cell, "4a0f14")
    x, y = HOLLY[digit]
    stamp(cell, x, y, ["gg.gg", "dgrgd", "..r.."], {"g": "4c9a3f", "d": "286240", "r": "e8303a"}, "1d3822")
    return cell


# ── 버섯: 흰 점이 있는 빨간 갓, 아래는 줄기 ───────────────────────────────────
def mushroom(digit):
    shape = body(CANDY[digit])
    cap = {p for p in shape if p[1] <= 5}
    for x in [x for x, y in shape if y == 5]:     # 갓은 줄기보다 한 칸씩 넓다
        cap |= {(q, y) for q in (x - 1, x + 1) for y in (4, 5) if (q, y) not in shape and (q, 6) not in shape}
    cell = {}
    for x, y in shape - cap:
        side = (x + 1, y) not in shape or (x, y + 1) not in shape
        cell[x, y] = "b9a68c" if y == 6 or side else "f4ead8" if (x - 1, y) not in shape else "dccdb4"
    for x, y in cap:
        low = (x, y + 1) not in cap
        cell[x, y] = "8e1f1d" if low else "e8544a" if (x, y - 1) not in cap else "c92e2a"
    left, right = min(x for x, y in cap), max(x for x, y in cap)
    for x, y in ((left + 2, 3), (left + 3, 3), (right - 2, 4), (right - 1, 4), (left + 1, 5), ((left + right) // 2 + 1, 2)):
        if (x, y) in cap:
            cell[x, y] = "ffffff"
    return outlined(cell, "3d1a17")


# ── 뼈: 끝마다 둥근 마디 ───────────────────────────────────────────────────
BONE = glyphs("""
.##..##.
########
.######.
##....##
##....##
##....##
##....##
##....##
##....##
.######.
########
.##..##.

.##.##
######
######
..###.
..##..
..##..
..##..
..##..
..###.
.######
.######
.##.##.

.##.##..
########
########
.##..###
.....###
....###.
...###..
..###...
.###..##
########
########
##...##.

##..##..
#######.
########
.##..###
.....##.
..####..
..####..
.....##.
.##..###
########
#######.
##..##..

##...##.
##...###
###..##.
.##..##.
.##..##.
.##..##.
.#######
########
########
....###.
....####
....##.#

.##..##.
########
########
###..##.
###.....
######..
#######.
.##.####
.....###
########
#######.
.##.##..

..##.##.
..######
.######.
.###.##.
###.....
######..
#######.
###.####
##....##
########
.######.
.##..##.

##...##.
########
########
##...###
.....##.
....###.
....##..
...###..
...##...
..####..
.######.
.##.##..

.##..##.
########
.######.
##....##
##....##
.######.
.######.
##....##
##....##
.######.
########
.##..##.
""")


def bone(digit):
    shape = body(BONE[digit])
    cell = {}
    for x, y in shape:
        if (x, y + 1) not in shape:
            cell[x, y] = "a9a588"
        elif (x + 1, y) not in shape:
            cell[x, y] = "cfcbb0"
        else:
            cell[x, y] = "fcfbf2" if (x, y - 1) not in shape or (x - 1, y) not in shape else "e6e3cd"
    return outlined(cell, "4a4738")


# ── 용암: 위는 검게 굳고 아래로 흘러내리는 용암 ─────────────────────────────────
DRIPS = [[(6, 1), (9, 2)], [(7, 2)], [(4, 1), (8, 2)], [(5, 2), (9, 1)], [(9, 2)], [(5, 1), (8, 2)], [(6, 2), (9, 1)],
         [(7, 2)], [(6, 1), (9, 2)], [(6, 2)]]


def lava(digit):
    shape = body(CANDY[digit], 1)
    top = {x: min(y for q, y in shape if q == x) for x, _ in shape}
    cell = {}
    for x, y in shape:
        if y == top[x] and y < 7 or y == top[x] + 1 and y < 4 and x % 4 == digit % 4:
            cell[x, y] = "6b4a46" if x % 3 else "4d3330"          # 굳은 껍질
        elif (x + 1, y) not in shape or (x, y + 1) not in shape:
            cell[x, y] = "f07a1c" if y < 8 else "d9480f"
        else:
            cell[x, y] = "fff0a0" if y < 5 else "ffd23f" if y < 9 else "ffab2e"
    for x, length in DRIPS[digit]:
        start = max(y for q, y in shape if q == x)
        for y in range(start, min(14, start + length) + 1):
            cell[x, y] = "ffab2e"
        cell[x, min(14, start + length)] = "ffe27a"
    return outlined(cell, "4a0f06")


# ── 레드스톤: 켜진 칸과 꺼진 칸이 보이는 전광판 (5x7 점) ─────────────────────────
DOTS = ["01110 10001 10011 10101 11001 10001 01110", "00100 01100 00100 00100 00100 00100 01110",
        "01110 10001 00001 00110 01000 10000 11111", "01110 10001 00001 00110 00001 10001 01110",
        "00010 00110 01010 10010 11111 00010 00010", "11111 10000 11110 00001 00001 10001 01110",
        "00110 01000 10000 11110 10001 10001 01110", "11111 00001 00001 00010 00100 00100 00100",
        "01110 10001 10001 01110 10001 10001 01110", "01110 10001 10001 01111 00001 00010 01100"]


def redstone(digit):
    cell = {(x, y): "2a1512" for x in range(2, 14) for y in range(16)}
    for y, row in enumerate(DOTS[digit].split()):
        for x, on in enumerate(row):
            for i in (0, 1):
                for j in (0, 1):
                    lit = "ffb39a" if i + j == 0 else "ff3b1f" if i + j == 1 else "c4170c"
                    if on == "1":
                        cell[3 + x * 2 + i, 1 + y * 2 + j] = lit
                    elif i + j == 0:
                        cell[3 + x * 2, 1 + y * 2] = "4f1c17"
    return cell


# ── 무지개: 여섯 색 띠와 발밑의 구름 ─────────────────────────────────────────
RAINBOW = ["f2554d", "f9912f", "ffd83d", "7ccb3a", "3fb4e6", "a463d6"]
CLOUD = [".ww..", "wwwww", ".bbb."]
CLOUDS = [(9, 12), (8, 12), (10, 12), (9, 12), (9, 12), (9, 12), (9, 12), (7, 12), (9, 12), (8, 12)]


def rainbow(digit):
    shape = body(CANDY[digit], 1)
    cell = {}
    for x, y in shape:
        color = bytes.fromhex(RAINBOW[(y - 1) // 2])
        if (x, y - 1) not in shape or (x - 1, y) not in shape:
            color = bytes(c + (255 - c) * 2 // 5 for c in color)
        elif (x + 1, y) not in shape:
            color = bytes(c * 4 // 5 for c in color)
        cell[x, y] = color.hex()
    cell = outlined(cell, "2f2a4f")
    stamp(cell, *CLOUDS[digit], CLOUD, {"w": "ffffff", "b": "c5dcf2"}, "5d7fae")
    return cell


# ── 황금: 세리프 숫자에 금괴 광택, 박힌 에메랄드 ───────────────────────────────
SERIF = glyphs("""
...####...
..######..
.###..###.
.###..###.
###....###
###....###
###....###
###....###
.###..###.
.###..###.
..######..
...####...

...###..
..####..
######..
##.###..
...###..
...###..
...###..
...###..
...###..
...###..
########
########

..#####...
.#######..
###..####.
###...###.
......###.
.....###..
....###...
...###....
..###...##
.###....##
##########
##########

##########
##########
##....###.
.....###..
....###...
...#####..
.....####.
.......###
##.....###
###...####
.########.
..######..

.....####.
....#####.
...######.
..###.###.
.###..###.
###...###.
##########
##########
......###.
......###.
....######
....######

.#########
.#########
.###....##
.###......
.#######..
.########.
......####
.......###
##.....###
###...####
.########.
..######..

....####..
..######..
.####.....
.###......
###.####..
#########.
####..####
###....###
###....###
.###..###.
.########.
..######..

##########
##########
##....####
##....###.
.....###..
.....###..
....###...
....###...
...###....
...###....
..#####...
..#####...

..######..
.###..###.
.###..###.
.###..###.
..######..
..######..
.###..###.
###....###
###....###
###....###
.########.
..######..
""")
GEMS = [(4, 7), (8, 7), (8, 7), (8, 6), (10, 8), (4, 3), (4, 8), (8, 7), (7, 6), (10, 5)]


def gold(digit):
    shape = body(SERIF[digit])
    cell = {}
    for x, y in shape:
        if (x, y + 1) not in shape or (x + 1, y) not in shape:
            cell[x, y] = "b26411"
        elif (x, y - 1) not in shape or (x - 1, y) not in shape:
            cell[x, y] = "fdf55f"
        else:
            cell[x, y] = "e9b115"
        if (x + y) % 9 == 4 and cell[x, y] != "b26411":
            cell[x, y] = "ffffff"
    x, y = GEMS[digit]
    for p, color in (((x, y), "b8ffd0"), ((x + 1, y), "17dd62"), ((x, y + 1), "17dd62"), ((x + 1, y + 1), "007b18")):
        if p in shape:
            cell[p] = color
    return outlined(cell, "5c2002")


# ── 파도: 흰 물마루 아래 깊어지는 물, 열대어 한 마리 ─────────────────────────────
FISHES = [(11, 12), (10, 12), (11, 1), (11, 12), (11, 1), (11, 12), (11, 1), (9, 12), (11, 12), (11, 12)]


def wave(digit):
    shape = body(CANDY[digit])
    cell = {}
    for x, y in shape:
        level = y + (x + digit) % 4 // 2                      # 물결치는 층
        color = "8fe3f5" if level < 6 else "4fb8e8" if level < 9 else "3183d3" if level < 12 else "2456ab"
        if (x, y - 1) not in shape:
            color = "ffffff"
        elif (x, y - 2) not in shape and x % 3 != digit % 3:
            color = "d4f6fb"
        cell[x, y] = color
    cell = outlined(cell, "173a70")
    x, y = FISHES[digit]
    stamp(cell, x, y, ["o.oo", "owok", "o.oo"], {"o": "f58a2c", "w": "ffffff", "k": "1a1a22"}, "173a70")
    return cell


# ── 양: 몽실몽실한 털과 얼굴 ─────────────────────────────────────────────────
def sheep(digit):
    shape = body(BEE[digit], 3)
    fluff = set(shape)
    for x, y in outlined(dict.fromkeys(shape, ""), "x"):
        near = sum(p in shape for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        if (x, y) not in shape and near == 1 and (x + 2 * y) % 3 and 1 < y and (x - 1, y) not in fluff and (x, y - 1) not in fluff:
            fluff.add((x, y))
    cell = {}
    for x, y in fluff:
        low = (x, y + 1) not in fluff or (x + 1, y) not in fluff
        curl = (x + 2 * y) % 5 == 0
        cell[x, y] = "b9c0c9" if low else "dde2e6" if curl else "ffffff"
    cell = outlined(cell, "59616e")
    left = min(x for x, y in shape if y <= 4)
    stamp(cell, left, 1, ["wwww", "fkfk", "ffpf"], {"w": "ffffff", "f": "e0b79a", "k": "2b2230", "p": "e58c8c"}, "59616e")
    return cell


# ── 판다: 둥근 귀, 눈 무늬, 검은 팔 띠 ──────────────────────────────────────
def panda(digit):
    shape = body(BEE[digit], 3)
    cell = {}
    for x, y in shape:
        low = (x, y + 1) not in shape or (x + 1, y) not in shape
        if y in (8, 9):
            cell[x, y] = "50505f" if low else "7a7a8c" if (x - 1, y) not in shape else "626274"
        else:
            cell[x, y] = "c3c6cc" if low else "ffffff"
    left, right = min(x for x, y in shape if y == 3), max(x for x, y in shape if y == 3)
    for x in (left, right - 1):
        if {(x, 4), (x + 1, 4), (x, 5), (x + 1, 5)} <= shape:
            cell[x, 4] = cell[x + 1, 5] = cell[x, 5] = "484856"
            cell[x + 1, 4] = "16161c"
    cell = outlined(cell, "202028")
    for x in (left - 1, right):
        stamp(cell, x, 1, ["kk", "kk"], {"k": "484856"}, "202028")
    return cell


# ── 수박: 씨 박힌 속살, 흰 속껍질, 초록 껍질 ─────────────────────────────────
def watermelon(digit):
    shape = body(CANDY[digit])
    cell = {}
    for x, y in shape:
        seed = (x * 3 + y * 5 + digit) % 11 == 0 and (x, y - 1) in shape and (x, y + 1) in shape
        cell[x, y] = "3b1512" if seed else "ff7a6b" if (x, y - 1) not in shape or (x - 1, y) not in shape else "e8382f"
    rind = outlined(cell, "c9ec8f")
    full = outlined(rind, "2f7a24")
    for (x, y), color in full.items():            # 껍질의 짙은 줄무늬
        if color == "2f7a24" and (x + y) % 4 < 2:
            full[x, y] = "17501a"
    return full


# ── 별밤: 달과 별이 뜬 밤하늘, 밝은 테두리 ─────────────────────────────────────
STARS = [[(4, 9), (10, 6), (6, 12)], [(8, 6), (7, 11)], [(5, 4), (9, 7), (5, 11)], [(5, 4), (10, 10), (6, 13)],
         [(9, 5), (5, 9), (10, 11)], [(5, 6), (10, 9), (6, 12)], [(5, 8), (10, 10), (7, 12)], [(5, 4), (9, 7), (7, 11)],
         [(5, 5), (10, 10), (5, 11)], [(5, 6), (10, 9), (6, 12)]]


def starry(digit):
    shape = body(BEE[digit])
    cell = {(x, y): "26307a" if y < 6 else "3b3f9c" if y < 9 else "5f49b4" if y < 12 else "9160c8" for x, y in shape}
    for x, y in STARS[digit]:
        if (x, y) in shape:
            cell[x, y] = "fff7b8"
            for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if p in shape:
                    cell[p] = "8a86d8"
    cell = outlined(cell, "b7bcff")
    x = min(12, max(x for x, y in shape if y < 7) - 1)
    stamp(cell, x, 0, [".mm", "mm.", "mm.", ".mm"], {"m": "ffe27a"}, "3a3270")
    return cell


# ── 케이크: 흘러내린 크림, 사이에 낀 잼, 위에 얹은 딸기 ──────────────────────────
def cake(digit):
    shape = body(BEE[digit], 3)
    cell = {}
    for x, y in shape:
        edge = (x, y + 1) not in shape or (x + 1, y) not in shape
        if y <= 6 + (2, 0, 1, 0, 2, 1)[(x + digit) % 6]:
            cell[x, y] = "e3d3d6" if edge else "fffaf5"
        elif y == 11:
            cell[x, y] = "d8343a"
        else:
            cell[x, y] = "a3602f" if edge else "dc9a5b" if (x - 1, y) not in shape else "c67f45"
    cell = outlined(cell, "4f2a18")
    top = sorted(x for x, y in shape if y == 3)
    x = top[len(top) // 2] - 1
    stamp(cell, x, 1, ["gg.", "rsr", "rrr"], {"g": "4c9a3f", "r": "e0302f", "s": "ffb0a0"}, "6b1515")
    return cell


# ── 다이너마이트: 묶은 막대, 흰 띠지, 타는 심지 ──────────────────────────────────
def tnt(digit):
    shape = body(CANDY[digit], 3)
    cell = {}
    for x, y in shape:
        stick = x % 3
        if y in (6, 11):
            cell[x, y] = "f7f3ea" if (x + 1, y) in shape else "cfc8ba"
        else:
            cell[x, y] = ("f0705a", "db2f1f", "a51c12")[stick]
        if (x, y - 1) not in shape and y < 6:
            cell[x, y] = "e8bd8c"                  # 막대 윗면
    cell = outlined(cell, "3f0b08")
    x = max(x for x, y in shape if y == 3) - 2
    cell[x, 2] = cell[x, 1] = "4a4038"
    cell[x + 1, 1] = cell[x + 2, 0] = "ffb02e"
    cell[x + 1, 0] = "fff3b0"
    cell[x + 2, 1] = "f0601e"
    return cell


# ── 네온: 속이 빈 유리관 테두리만 빛난다 ───────────────────────────────────────
def neon(digit):
    shape = body(BEE[digit])
    cell = {}
    for x, y in shape:
        rim = any(p not in shape for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
        cell[x, y] = ("ffe3fb" if y < 8 else "dffcff") if rim else "2a1140" if y < 8 else "10254a"
    return {p: c if p in shape else "ff3fc8" if p[1] < 8 else "22c7f2" for p, c in outlined(cell, "").items()}


# ── 돌벽돌: 네모반듯한 벽돌 숫자에 이끼 ──────────────────────────────────────
F, L, R, B = "##########", "###.......", ".......###", "###....###"
SQUARE = [[F] * 2 + [B] * 8 + [F] * 2,
          [".#####.."] * 2 + ["...###.."] * 8 + ["########"] * 2,
          [F] * 2 + [R] * 3 + [F] * 2 + [L] * 3 + [F] * 2,
          [F] * 2 + [R] * 3 + ["..########"] * 2 + [R] * 3 + [F] * 2,
          [B] * 6 + [F] * 2 + [R] * 4,
          [F] * 2 + [L] * 3 + [F] * 2 + [R] * 3 + [F] * 2,
          [F] * 2 + [L] * 3 + [F] * 2 + [B] * 3 + [F] * 2,
          [F] * 2 + [R] * 10,
          [F] * 2 + [B] * 3 + [F] * 2 + [B] * 3 + [F] * 2,
          [F] * 2 + [B] * 3 + [F] * 2 + [R] * 3 + [F] * 2]
MOSS = ["ggg", "gd.", "g.."]


def stonebrick(digit):
    shape = body(SQUARE[digit])
    cell = {}
    for x, y in shape:
        course = (y - 2) // 2
        if (x + course % 2 * 2) % 5 == 2:
            cell[x, y] = "858585"                  # 세로 줄눈
        else:
            cell[x, y] = "d2d2d2" if (y - 2) % 2 == 0 else "a6a6a6"
    for ox, oy in ((3, 2), (10, 12)) if digit % 2 else ((10, 2), (3, 11)):
        for j, row in enumerate(MOSS):
            for i, c in enumerate(row):
                if c != "." and (ox + i, oy + j) in shape:
                    cell[ox + i, oy + j] = {"g": "7f9a3c", "d": "5b7427"}[c]
    return outlined(cell, "2e2e2e")


DRAW = {"cherry": cherry, "amethyst": amethyst, "bee": bee, "bamboo": bamboo, "christmas": christmas,
        "mushroom": mushroom, "bone": bone, "lava": lava, "redstone": redstone, "rainbow": rainbow,
        "gold": gold, "wave": wave, "sheep": sheep, "panda": panda, "watermelon": watermelon,
        "starry": starry, "cake": cake, "tnt": tnt, "neon": neon, "stonebrick": stonebrick}


def cell_image(skin, digit):
    image = Image.new("RGBA", (16, 16))
    for (x, y), color in DRAW[skin](digit).items():
        if 0 <= x < 16 and 0 <= y < 16:
            image.putpixel((x, y), tuple(bytes.fromhex(color)) + (255,))
    return image


def write():
    ICONS.mkdir(parents=True, exist_ok=True)
    for skin, _ in NEW:
        strip = Image.new("RGBA", (160, 16))
        for digit in range(10):
            strip.paste(cell_image(skin, digit), (digit * 16, 0))
        strip.resize((320, 32), Image.NEAREST).save(SKINS / f"{skin}.png")
        cell_image(skin, 7).save(ICONS / f"{skin}.png")


def number(skin, text):
    """게임처럼 글자마다 빈 열을 잘라 내고 이어 붙인 숫자."""
    strip = Image.open(SKINS / f"{skin}.png").convert("RGBA").resize((160, 16), Image.NEAREST)
    parts = []
    for c in text:
        cell = strip.crop((int(c) * 16, 0, int(c) * 16 + 16, 16))
        box = cell.getbbox()
        parts.append(cell.crop((box[0], 0, box[2], 16)))
    out = Image.new("RGBA", (sum(p.width for p in parts), 16))
    x = 0
    for part in parts:
        out.paste(part, (x, 0))
        x += part.width
    return out


def preview(path):
    """왼쪽부터 이름, 0~9(어두운 배경), 일반·치명타 예(밝은 배경, 어두운 배경)."""
    from PIL import ImageDraw, ImageFont
    font = ImageFont.truetype(str(ROOT.parent / "Kokonut_UI/src/main/resources/resource-pack/assets/coreui/font/galmuri11.ttf"), 24)
    scale, row, left = 3, 60, 162
    digits, sample = 10 * 17 * scale + 16, 84 * scale
    width, head = left + digits + sample * 2, 44
    image = Image.new("RGBA", (width, head + row * (len(NAMES) + len(NEW)) + 80), (32, 33, 38, 255))
    draw = ImageDraw.Draw(image)
    dark, light = (43, 45, 52, 255), (158, 196, 226, 255)
    for x, text in ((left, "0~9"), (left + digits, "일반 27 · 치명타 386"), (left + digits + sample, "일반 27 · 치명타 386")):
        draw.text((x + 8, 10), text, font=font, fill=(200, 200, 205))
    y = head
    for group, color in ((NAMES, (170, 172, 180)), (NEW[:10], (255, 214, 104)), (NEW[10:], (140, 220, 255))):
        for skin, name in group:
            draw.rectangle((left, y, left + digits - 1, y + row - 1), fill=dark)
            draw.rectangle((left + digits, y, left + digits + sample - 1, y + row - 1), fill=light)
            draw.rectangle((left + digits + sample, y, width, y + row - 1), fill=(24, 25, 29, 255))
            draw.text((12, y + 16), name, font=font, fill=color)
            strip = Image.open(SKINS / f"{skin}.png").convert("RGBA").resize((160, 16), Image.NEAREST)
            for digit in range(10):
                art = strip.crop((digit * 16, 0, digit * 16 + 16, 16)).resize((16 * scale, 16 * scale), Image.NEAREST)
                image.alpha_composite(art, (left + 8 + digit * 17 * scale, y + 6))
            for column in range(2):
                x = left + digits + sample * column + 10
                for text in ("27", "386"):
                    art = number(skin, text)
                    art = art.resize((art.width * scale, art.height * scale), Image.NEAREST)
                    image.alpha_composite(art, (x, y + 6))
                    x += 32 * scale
            y += row
        y += 40
    image.crop((0, 0, width, y - 40)).save(path)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--preview"]:
        preview(sys.argv[2])
    else:
        write()
