import os
ENTRY_TEXT = """Kitchen Santal 33 - inspired DIY formula, ~50 g at 20%
Top (1.8 g): cardamom 0.6 g, FCF bergamot 0.8 g, pink pepper 0.4 g
Heart (3.7 g): iris butter 1.2 g, violet leaf 0.3 g, papyrus/suede 1.2 g, white lily 1.0 g
Base (4.5 g): Australian sandalwood 3.2 g, cedarwood 1.5 g, leather 0.5 g, ambroxan 0.2 g, musk 0.1 g
Dilution: 10.2 g concentrate + 50.5 g 96% ethanol = 60.7 g at 20%
Mix: weigh into amber glass bottle, add alcohol, cap, swirl.
Macerate: 2 weeks dark cool, swirl daily first 3 days, then leave.
Safety: external use only. Patch test: apply drop to inner forearm, cover, 24-48 h, skip on redness/itch. FCF bergamot less phototoxic; avoid sun on applied area.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print("wrote %s" % path)

if __name__ == "__main__":
    main()