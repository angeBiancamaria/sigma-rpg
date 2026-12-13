from pathlib import Path
from PIL import Image, ImageDraw
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "sprites"

# ID, name, HP, Aura, level, rizz, sigma,
# brainrot, fanum, XP, color, special, ultimate,
# physical threshold, aura threshold, special damage.

ENEMIES = [
    (
        4, "FANUM TAX COLLECTOR",
        110, 950, 3, 10, 5, 12, 5, 110,
        (230, 185, 90),
        "FANUM TAX", "ABSOLUTE TAXATION",
        20, 45, 180
    ),
    (
        5, "BRAINROT SLIME",
        145, 800, 3, 6, 4, 12, 3, 115,
        (120, 230, 100),
        "BRAINROT REGEN", "SLIME APOCALYPSE",
        20, 45, 75
    ),
    (
        6, "MEWING GOLEM",
        220, 750, 4, 14, 18, 5, 2, 130,
        (110, 210, 230),
        "PERFECT MEWING", "ABSOLUTE JAWLINE",
        55, 65, 36
    ),
    (
        7, "PHANTOM OF OHIO",
        90, 1300, 4, 7, 3, 18, 8, 150,
        (185, 120, 255),
        "NEGATIVE AURA CURSE", "ETERNAL OHIO",
        15, 50, 140
    ),
]

PATHS = [
    "src/enemy_catalog.brainrot",
    "src/domain.brainrot",
    "src/enemy_ui.brainrot",
    "src/animations.brainrot",
]

files = {
    p: (ROOT / p).read_text()
    for p in PATHS
}


def replace(path, old, new):
    tokens = re.findall(r'"[^"\n]*"|\w+|[^\s]', old)
    pattern = r"\s*".join(
        re.escape(t) for t in tokens
    )

    result, count = re.subn(
        pattern,
        lambda m: new,
        files[path]
    )

    if count != 1:
        raise SystemExit(
            f"{path}: block missing or ambiguous:\n"
            f"{old}\nNo file modified."
        )

    files[path] = result


def before(path, anchor, code):
    replace(path, anchor, code + "\n    " + anchor)


def after(path, anchor, code):
    replace(path, anchor, anchor + "\n" + code)


def function_end(path, name):
    text = files[path]

    match = re.search(
        rf"\b(?:skibidi|rizz)\s+{name}\s*\([^)]*\)\s*\{{",
        text
    )

    if not match:
        raise SystemExit(f"Function not found: {name}")

    depth = 1

    for pos in range(match.end(), len(text)):
        if text[pos] == "{":
            depth += 1
        elif text[pos] == "}":
            depth -= 1

            if depth == 0:
                return pos

    raise SystemExit(f"Invalid function: {name}")


def append_function(path, name, code):
    pos = function_end(path, name)

    files[path] = (
        files[path][:pos]
        + "\n" + code + "\n"
        + files[path][pos:]
    )


def draw_name(name, color, x="x", y="y", size="size"):
    r, g, b = color

    return (
        f'rl_draw_text("{name}", '
        f'{x}, {y}, {size}, '
        f'{r}, {g}, {b}, 255);'
    )


def install_catalog():
    p = "src/enemy_catalog.brainrot"

    replace(
        p,
        "rizz enemyCount() { bussin 4; }",
        "rizz enemyCount() {\n    bussin 8;\n}"
    )

    stats = ""
    names = ""

    for entry in ENEMIES:
        (
            eid, name, hp, aura, level,
            rizz, sigma, brainrot, fanum, xp,
            color, special, ultimate,
            physical, aura_limit, damage
        ) = entry

        stats += f"""
    edgy (id == {eid}) {{
        enemy[0].maxHp = {hp};
        enemy[0].maxAura = {aura};
        enemy[0].level = {level};
        enemy[0].charisma = {rizz};
        enemy[0].sigma = {sigma};
        enemy[0].brainrot = {brainrot};
        enemy[0].fanum = {fanum};
        enemy[0].xpReward = {xp};
    }}
"""

        names += f"""
    edgy (id == {eid}) {{
        {draw_name(name, color)}
    }}
"""

    before(
        p,
        "enemy[0].hp = enemy[0].maxHp;",
        stats
    )

    append_function(p, "drawEnemyName", names)


def install_combat():
    p = "src/domain.brainrot"

    # Store information about special effects.

    after(
        p,
        "gang DomainState {",
        """    rizz enemyEffect;
    rizz enemyEffectValue;"""
    )

    after(
        p,
        "power[0].enemyId = 0;",
        """    power[0].enemyEffect = 0;
    power[0].enemyEffectValue = 0;"""
    )

    after(
        p,
        "rizz clashDamage = 0;",
        """    rizz effectAmount = 0;"""
    )

    after(
        p,
        "power[0].lastMove = action;",
        """    power[0].enemyEffect = 0;
    power[0].enemyEffectValue = 0;"""
    )

    # Enemy AI.

    ai = ""

    for entry in ENEMIES:
        eid = entry[0]
        physical = entry[13]
        aura_limit = entry[14]

        ai += f"""
    edgy (power[0].enemyId == {eid}) {{
        physical = {physical};
        auraLimit = {aura_limit};
    }}
"""

    before(
        p,
        "edgy (power[0].enemyCharge >= 100) {",
        ai
    )

    # Special damage.

    special = ""

    for entry in ENEMIES:
        special += f"""
        edgy (enemy.species == {entry[0]}) {{
            bussin {entry[15]};
        }}
"""

    after(
        p,
        "edgy (move == 2) {",
        special
    )

    # Golem guard and Phantom dodge.
    # This happens after the Domain Clash branch,
    # before ordinary damage is applied.

    before(
        p,
        "edgy (kind == 0) { edgy (enemy[0].species == 2 && damage > 0) {",
        """
    edgy (enemy[0].species == 6 &&
          enemyAction == 2 &&
          damage > 0) {

        damage = damage * 60 / 100;

        edgy (damage < 1) {
            damage = 1;
        }

        power[0].enemyEffect = 3;
        power[0].enemyEffectValue = 40;
    }

    edgy (enemy[0].species == 7 &&
          action < 5 &&
          damage > 0) {

        roll = gamba(100);

        edgy (roll < 20) {
            damage = 0;
            power[0].critical = 0;
            power[0].enemyEffect = 4;
        }
    }
"""
    )

    # Tax Collector, Slime and Phantom use
    # Aura damage for their special attacks.

    replace(
        p,
        "enemy[0].species != 1",
        """enemy[0].species != 1 &&
           enemy[0].species != 4 &&
           enemy[0].species != 5 &&
           enemy[0].species != 7"""
    )

    # Tax Collector: recover half of Aura stolen.
    # Cap recovery to actual damage and missing Aura.

    before(
        p,
        "player[0].aura = player[0].aura - retaliation;",
        """
        edgy (enemy[0].species == 4 &&
              enemyAction == 2) {

            effectAmount = retaliation + 0;

            edgy (effectAmount > player[0].aura) {
                effectAmount = player[0].aura + 0;
            }

            effectAmount = effectAmount / 2;

            edgy (enemy[0].aura + effectAmount >
                  enemy[0].maxAura) {

                effectAmount =
                    enemy[0].maxAura - enemy[0].aura;
            }

            enemy[0].aura =
                enemy[0].aura + effectAmount;

            power[0].enemyEffect = 1;
            power[0].enemyEffectValue =
                effectAmount + 0;
        }
"""
    )

    # Slime regeneration and Phantom curse.

    before(
        p,
        "edgy (player[0].hp < 0) {",
        """
    edgy (enemy[0].species == 5 &&
          enemyAction == 2) {

        effectAmount = 30;

        edgy (enemy[0].hp + effectAmount >
              enemy[0].maxHp) {

            effectAmount =
                enemy[0].maxHp - enemy[0].hp;
        }

        enemy[0].hp =
            enemy[0].hp + effectAmount;

        power[0].enemyEffect = 2;
        power[0].enemyEffectValue =
            effectAmount + 0;
    }

    edgy (enemy[0].species == 7 &&
          enemyAction == 2) {

        effectAmount = 35;

        edgy (effectAmount > power[0].charge) {

            effectAmount = power[0].charge + 0;
        }

        power[0].charge =
            power[0].charge - effectAmount;

        power[0].enemyEffect = 5;
        power[0].enemyEffectValue =
            effectAmount + 0;
    }
"""
    )


def install_enemy_ui():
    p = "src/enemy_ui.brainrot"

    if not re.search(
        r"drawEnemyMoveName\s*\(\s*rizz species",
        files[p]
    ):
        raise SystemExit(
            "Unique enemy names not installed."
        )

    specials = ""
    ultimates = ""

    for entry in ENEMIES:
        eid = entry[0]
        color = entry[10]

        specials += f"""
        edgy (species == {eid}) {{
            {draw_name(entry[11], color)}
        }}
"""

        ultimates += f"""
        edgy (species == {eid}) {{
            {draw_name(entry[12], color)}
        }}
"""

    after(
        p,
        "edgy (move == 2) {",
        specials
    )

    after(
        p,
        "edgy (move == 3) {",
        ultimates
    )

    # Special effect feedback.

    append_function(
        p,
        "drawEnemyAwakening",
        """
    edgy (fx.frame >= 12 &&
          fx.frame <= 48 &&
          power.clash == 0) {

        edgy (power.enemyEffect == 3) {

            rl_draw_text(
                "PERFECT GUARD -40%",
                820, 420, 20,
                110, 210, 230, 255
            );
        }

        edgy (power.enemyEffect == 4) {

            rl_draw_text(
                "DODGED!",
                895, 420, 24,
                185, 120, 255, 255
            );
        }
    }

    edgy (fx.frame >= 30 &&
          fx.frame <= 48 &&
          power.clash == 0) {

        edgy (power.enemyEffect == 1) {

            rl_draw_text_int(
                "AURA STOLEN +",
                power.enemyEffectValue, 0,
                810, 395, 20,
                230, 185, 90, 255
            );
        }

        edgy (power.enemyEffect == 2) {

            rl_draw_text_int(
                "REGEN HP +",
                power.enemyEffectValue, 0,
                840, 395, 20,
                120, 230, 100, 255
            );
        }

        edgy (power.enemyEffect == 5) {

            rl_draw_text_int(
                "ULT CHARGE -",
                power.enemyEffectValue, 0,
                180, 395, 20,
                185, 120, 255, 255
            );
        }
    }
"""
    )


def install_colors():
    p = "src/animations.brainrot"

    colors = ""
    auras = ""

    for entry in ENEMIES:
        slot = entry[0] + 5
        r, g, b = entry[10]

        colors += f"""
    edgy (classId == {slot}) {{
        red = {r};
        green = {g};
        blue = {b};
    }}
"""

        auras += f"""
        edgy (classId == {slot}) {{

            drawAura(
                x, y, visibleAura, maximum,
                {r}, {g}, {b}
            );
        }}
"""

    before(
        p,
        "edgy (maximum > 0) {",
        colors
    )

    before(
        p,
        "drawFxParticles(x, y, aura, maximum, classId, clock, opacity);",
        auras
    )


# PIXEL ART GENERATION

def canvas():
    image = Image.new("RGBA", (48, 48))
    return image, ImageDraw.Draw(image)


def collector():
    image, d = canvas()

    d.polygon(
        [(12, 19), (20, 15), (30, 15),
         (38, 22), (42, 44), (6, 44)],
        fill="#211922"
    )

    d.polygon(
        [(14, 22), (22, 18), (28, 18),
         (35, 24), (37, 41), (11, 41)],
        fill="#795333"
    )

    d.rectangle((15, 8, 32, 21), fill="#cf9874")
    d.rectangle((13, 3, 34, 10), fill="#45312b")
    d.rectangle((9, 10, 38, 13), fill="#68472d")
    d.rectangle((17, 15, 20, 16), fill="#221b21")
    d.rectangle((27, 15, 30, 16), fill="#221b21")
    d.rectangle((20, 19, 28, 20), fill="#763c31")

    d.polygon(
        [(19, 22), (29, 22), (25, 32)],
        fill="#d6b66e"
    )

    d.rectangle((22, 32, 25, 40), fill="#ddb65c")

    d.rectangle((33, 27, 44, 43), fill="#312629")
    d.rectangle((35, 29, 42, 41), fill="#bb9345")
    d.rectangle((37, 31, 40, 39), fill="#f3cc68")
    d.rectangle((35, 34, 42, 36), fill="#f3cc68")

    d.rectangle((12, 41, 20, 46), fill="#2b2329")
    d.rectangle((27, 41, 34, 46), fill="#2b2329")

    return image


def slime():
    image, d = canvas()

    d.polygon(
        [(2, 37), (8, 24), (16, 20),
         (20, 9), (28, 9), (33, 20),
         (41, 24), (46, 38),
         (39, 44), (8, 44)],
        fill="#183027"
    )

    d.polygon(
        [(5, 36), (11, 26), (18, 23),
         (22, 12), (26, 12), (31, 23),
         (38, 26), (43, 37),
         (37, 41), (10, 41)],
        fill="#5aad50"
    )

    d.polygon(
        [(11, 27), (20, 24), (23, 16),
         (25, 16), (21, 32), (10, 34)],
        fill="#a0e37e"
    )

    d.rectangle((16, 29, 19, 34), fill="#23352d")
    d.rectangle((29, 29, 32, 34), fill="#23352d")
    d.rectangle((21, 36, 27, 37), fill="#355b3b")

    d.rectangle((7, 37, 13, 39), fill="#b7f09c")
    d.rectangle((34, 38, 39, 40), fill="#397f3c")

    return image


def golem():
    image, d = canvas()

    d.polygon(
        [(15, 4), (32, 4), (32, 17),
         (41, 18), (44, 35), (34, 35),
         (34, 46), (25, 46), (25, 35),
         (21, 35), (21, 46), (11, 46),
         (11, 35), (3, 35), (6, 18),
         (15, 17)],
        fill="#20232c"
    )

    d.rectangle((17, 6, 30, 20), fill="#85848d")
    d.rectangle((12, 21, 35, 35), fill="#686c76")
    d.rectangle((6, 21, 10, 33), fill="#93939c")
    d.rectangle((37, 21, 41, 33), fill="#93939c")
    d.rectangle((14, 37, 19, 43), fill="#93939c")
    d.rectangle((27, 37, 31, 43), fill="#93939c")

    d.rectangle((18, 11, 21, 12), fill="#78e0ec")
    d.rectangle((26, 11, 29, 12), fill="#78e0ec")
    d.rectangle((18, 16, 29, 19), fill="#b8bac0")

    d.rectangle((21, 23, 27, 30), fill="#26353e")
    d.rectangle((23, 24, 25, 29), fill="#78e0ec")

    return image


def phantom():
    image, d = canvas()

    d.polygon(
        [(4, 39), (12, 19), (16, 7),
         (24, 2), (32, 7), (36, 19),
         (44, 39), (35, 35), (29, 46),
         (23, 38), (16, 45), (11, 36)],
        fill="#352344"
    )

    d.polygon(
        [(11, 35), (18, 18), (18, 9),
         (24, 5), (30, 9), (30, 18),
         (37, 35), (29, 31), (23, 38),
         (17, 32)],
        fill="#8460ba"
    )

    d.polygon(
        [(17, 13), (24, 9), (31, 13),
         (29, 22), (19, 22)],
        fill="#191524"
    )

    d.rectangle((19, 15, 21, 17), fill="#e7b6ff")
    d.rectangle((27, 15, 29, 17), fill="#e7b6ff")

    d.rectangle((22, 25, 25, 31), fill="#d8a6fc")
    d.rectangle((20, 27, 27, 29), fill="#d8a6fc")

    return image


def prepare_sprites():
    with Image.open(ASSETS / "sigma-atlas.png") as img:
        original = img.convert("RGBA")

    if original.height != 144:
        raise SystemExit("Unexpected atlas height.")

    if original.width not in (1296, 1872):
        raise SystemExit(
            f"Unexpected atlas width: {original.width}"
        )

    atlas = Image.new("RGBA", (1872, 144))

    # Preserve the nine existing sprites.
    atlas.paste(original.crop((0, 0, 1296, 144)))

    sprites = [
        ("fanum-tax-collector", collector),
        ("brainrot-slime", slime),
        ("mewing-golem", golem),
        ("phantom-of-ohio", phantom),
    ]

    output = {}

    for slot, (name, create) in enumerate(
        sprites, start=9
    ):
        sprite = create().resize(
            (144, 144),
            Image.Resampling.NEAREST
        )

        atlas.paste(sprite, (slot * 144, 0))
        output[ASSETS / f"{name}.png"] = sprite

    output[ASSETS / "sigma-atlas.png"] = atlas

    output[ASSETS / "sigma-clash-atlas.png"] = (
        atlas.resize(
            (7488, 576),
            Image.Resampling.NEAREST
        )
    )

    return output


def main():
    sprites_only = "--sprites-only" in sys.argv

    if not sprites_only:

        if "FANUM TAX COLLECTOR" in files[PATHS[0]]:
            raise SystemExit(
                "Reinforcements already installed."
            )

        install_catalog()
        install_combat()
        install_enemy_ui()
        install_colors()

    # Validate atlas before writing anything.
    images = prepare_sprites()

    if not sprites_only:
        for path, content in files.items():
            (ROOT / path).write_text(content)
            print("UPDATED:", path)

    for path, image in images.items():
        image.save(path)
        print("CREATED:", path.name)

    print("OHIO ARMY - REINFORCEMENTS ARRIVED!")
    print("Enemies: 8")
    print("Battle atlas: 1872 x 144")
    print("Clash atlas: 7488 x 576")


if __name__ == "__main__":
    main()
