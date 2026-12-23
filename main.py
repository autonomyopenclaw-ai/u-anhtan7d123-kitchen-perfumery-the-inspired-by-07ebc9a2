import os
ENTRY_TEXT = """Kitchen Santal 33 - inspired DIY formula, ~50 g at 20%
Top (1.8 g): cardamom 0.6 g, bergamot 0.8 g, pink pepper 0.4 g
Heart (3.7 g): iris butter 1.2 g, violet leaf 0.3 g, papyrus accord 1.2 g
Base (4.5 g): Australian sandalwood 3.2 g, Virginia cedarwood 1.5 g, leather accord 0.5 g, ambroxan 0.2 g, white musk 0.1 g
Concentrate: 10.2 g, diluted 20% with 50.5 g perfumer's ethanol (96%)
Mix: weigh into an amber glass bottle, add alcohol, cap, swirl.
Macerate: 2 weeks dark and cool, swirl daily for 3 days, then leave.
Safety: external use only. Patch test: apply one drop to inner forearm, cover, wait 24-48 h, skip on redness or itching.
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