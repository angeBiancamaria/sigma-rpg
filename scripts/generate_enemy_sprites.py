from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "sprites"

SIZE = 48
CELL = 144

NEAREST = Image.Resampling.NEAREST

OUTLINE = "#15121f"


def canvas():
    image = Image.new("RGBA", (SIZE, SIZE))
    return image, ImageDraw.Draw(image)


def toilet():
    image, d = canvas()

    # Tank
    d.rectangle((24, 12, 41, 34), fill=OUTLINE)
    d.rectangle((26, 14, 39, 32), fill="#a9b5cf")
    d.rectangle((27, 15, 36, 28), fill="#e7edf5")
    d.rectangle((23, 10, 42, 14), fill=OUTLINE)
    d.rectangle((25, 11, 40, 12), fill="#f0f3ff")

    # Bowl
    d.polygon(
        [(5, 23), (36, 23), (36, 30),
         (31, 36), (28, 37), (28, 41),
         (35, 41), (35, 45), (15, 45),
         (15, 41), (20, 40), (20, 36),
         (10, 33), (5, 29)],
        fill=OUTLINE
    )

    d.polygon(
        [(7, 25), (34, 25), (34, 30),
         (28, 35), (26, 36), (26, 42),
         (33, 42), (33, 43), (17, 43),
         (22, 39), (22, 35), (12, 31)],
        fill="#aab7ce"
    )

    d.rectangle((8, 24, 33, 28), fill="#f0f3fa")
    d.rectangle((11, 25, 30, 26), fill="#626982")
    d.rectangle((22, 35, 25, 41), fill="#e3e8f4")

    # Neck
    d.rectangle((16, 16, 23, 26), fill=OUTLINE)
    d.rectangle((18, 18, 21, 24), fill="#b87b67")

    # Head
    d.polygon(
        [(10, 8), (14, 3), (25, 3),
         (30, 9), (29, 19), (25, 23),
         (15, 23), (10, 17)],
        fill=OUTLINE
    )

    d.polygon(
        [(12, 9), (16, 5), (24, 5),
         (28, 10), (27, 18), (24, 21),
         (16, 21), (12, 16)],
        fill="#c48b75"
    )

    # Hair
    d.rectangle((12, 6, 25, 10), fill="#42303c")
    d.rectangle((12, 10, 14, 12), fill="#42303c")
    d.rectangle((16, 5, 23, 6), fill="#65505a")

    # Cursed eyes
    d.rectangle((13, 12, 17, 15), fill=OUTLINE)
    d.rectangle((22, 12, 26, 15), fill=OUTLINE)
    d.rectangle((14, 13, 16, 14), fill="#a9fff1")
    d.rectangle((23, 13, 25, 14), fill="#a9fff1")

    # Grin
    d.rectangle((15, 17, 25, 19), fill="#562b40")
    d.rectangle((16, 17, 24, 17), fill="#fff1d2")

    return image


def knight():
    image, d = canvas()

    # Cape
    d.polygon(
        [(14, 16), (34, 16), (40, 40),
         (30, 44), (8, 42)],
        fill="#34233f"
    )

    # Legs
    d.rectangle((13, 29, 23, 45), fill=OUTLINE)
    d.rectangle((26, 29, 35, 45), fill=OUTLINE)

    d.rectangle((15, 30, 20, 41), fill="#46546b")
    d.rectangle((28, 30, 32, 41), fill="#46546b")

    d.rectangle((11, 42, 22, 44), fill="#718196")
    d.rectangle((26, 42, 36, 44), fill="#718196")

    # Armor
    d.polygon(
        [(13, 16), (23, 13), (35, 17),
         (38, 25), (31, 34), (16, 34),
         (10, 24)],
        fill=OUTLINE
    )

    d.polygon(
        [(15, 18), (23, 16), (33, 19),
         (34, 24), (29, 31), (18, 31)],
        fill="#46566e"
    )

    d.rectangle((21, 18, 24, 30), fill="#8397ad")
    d.rectangle((17, 30, 31, 32), fill="#202c3e")

    # Helmet
    d.polygon(
        [(13, 7), (17, 2), (29, 2),
         (34, 7), (34, 17), (29, 21),
         (18, 21), (13, 16)],
        fill=OUTLINE
    )

    d.polygon(
        [(15, 8), (19, 4), (28, 4),
         (32, 8), (32, 16), (28, 19),
         (19, 19), (15, 15)],
        fill="#63788f"
    )

    d.rectangle((17, 10, 30, 15), fill="#192335")
    d.rectangle((18, 11, 29, 12), fill="#65dfff")
    d.rectangle((22, 5, 24, 9), fill="#9aafc1")

    # Shield
    d.polygon(
        [(3, 21), (12, 18), (20, 23),
         (18, 36), (11, 43), (4, 36)],
        fill=OUTLINE
    )

    d.polygon(
        [(5, 23), (12, 20), (18, 24),
         (16, 35), (11, 40), (6, 34)],
        fill="#60768e"
    )

    d.polygon(
        [(8, 25), (12, 23), (15, 26),
         (14, 33), (11, 37), (8, 33)],
        fill="#293c53"
    )

    d.rectangle((10, 26, 12, 33), fill="#69d8ff")

    # Sword
    d.polygon(
        [(38, 4), (41, 9), (41, 29),
         (35, 29), (35, 9)],
        fill=OUTLINE
    )

    d.rectangle((37, 10, 39, 28), fill="#b5d4dd")
    d.rectangle((33, 28, 43, 31), fill="#c3a061")
    d.rectangle((37, 31, 39, 38), fill="#6c3e46")

    return image


def impostor():
    image, d = canvas()

    # Legs and cloak
    d.polygon(
        [(14, 18), (32, 18), (38, 43),
         (28, 40), (25, 45), (18, 39),
         (8, 44)],
        fill=OUTLINE
    )

    d.polygon(
        [(16, 21), (30, 21), (35, 40),
         (25, 34), (11, 40)],
        fill="#8f294c"
    )

    d.rectangle((17, 32, 21, 43), fill="#34283d")
    d.rectangle((26, 32, 30, 43), fill="#34283d")

    d.rectangle((14, 42, 22, 45), fill=OUTLINE)
    d.rectangle((26, 42, 34, 45), fill=OUTLINE)

    # Torso
    d.polygon(
        [(16, 20), (30, 20), (31, 29),
         (24, 35), (17, 31)],
        fill="#463348"
    )

    d.rectangle((17, 28, 30, 30), fill="#231b2c")
    d.rectangle((21, 28, 25, 30), fill="#d6b66e")

    # Hood
    d.polygon(
        [(9, 15), (13, 6), (19, 2),
         (29, 4), (35, 10), (37, 19),
         (30, 25), (15, 24)],
        fill=OUTLINE
    )

    d.polygon(
        [(11, 15), (15, 8), (20, 4),
         (28, 6), (33, 11), (34, 19),
         (29, 22), (16, 22)],
        fill="#ad3658"
    )

    d.polygon(
        [(16, 13), (29, 13), (31, 19),
         (26, 22), (18, 20)],
        fill="#251c30"
    )

    d.rectangle((17, 15, 20, 16), fill="#ff9ec5")
    d.rectangle((25, 15, 28, 16), fill="#ff9ec5")

    # Daggers
    d.polygon(
        [(3, 12), (13, 24), (10, 28),
         (5, 22)],
        fill="#d8c4cc"
    )

    d.polygon(
        [(44, 12), (42, 23), (36, 29),
         (33, 25)],
        fill="#d8c4cc"
    )

    d.rectangle((8, 25, 14, 27), fill="#b48b55")
    d.rectangle((33, 25, 39, 27), fill="#b48b55")

    return image


def main():
    atlas_path = ASSETS / "sigma-atlas.png"

    with Image.open(atlas_path) as source:
        original = source.convert("RGBA")

    if original.height != CELL:
        raise SystemExit("Unexpected atlas height.")

    if original.width not in (CELL * 6, CELL * 9):
        raise SystemExit("Unexpected atlas width.")

    atlas = Image.new("RGBA", (CELL * 9, CELL))

    # Keep the five original classes and the goblin.
    atlas.paste(original.crop((0, 0, CELL * 6, CELL)))

    enemies = [
        ("skibidi-toilet", toilet),
        ("anti-sigma-knight", knight),
        ("rizzler-impostor", impostor),
    ]

    for slot, (name, create) in enumerate(enemies, start=6):
        sprite = create().resize((CELL, CELL), NEAREST)

        sprite.save(ASSETS / f"{name}.png")

        atlas.paste(sprite, (slot * CELL, 0))

        print(f"CREATED: {name} - SLOT {slot}")

    atlas.save(atlas_path)

    clash = atlas.resize(
        (atlas.width * 4, atlas.height * 4),
        NEAREST,
    )

    clash.save(ASSETS / "sigma-clash-atlas.png")

    print("OHIO ARMY - SPRITES GENERATED!")
    print("Battle atlas:", atlas.size)
    print("Clash atlas:", clash.size)


if __name__ == "__main__":
    main()
