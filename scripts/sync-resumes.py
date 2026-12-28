from pathlib import Path

SOURCE_DIR = Path(__file__).resolve().parent.parent / "src"
CANONICAL = SOURCE_DIR / "resume.tex"
VARIANTS = (
    "resume-ibm-plex-sans.tex",
    "resume-roboto.tex",
    "resume-latin-modern.tex",
)
FONT_START = "% BEGIN FONT SETUP\n"
FONT_END = "% END FONT SETUP\n"
GENERATED_NOTICE = "% Synced from resume.tex. Edit resume.tex and run task sync.\n"


def split_font_setup(path, source):
    if source.count(FONT_START) != 1 or source.count(FONT_END) != 1:
        raise SystemExit(f"{path.name}: expected one font setup block")

    before, _, remainder = source.partition(FONT_START)
    setup, end, after = remainder.partition(FONT_END)
    if not end or not setup.strip():
        raise SystemExit(f"{path.name}: expected a nonempty font setup block")
    return before, setup, after


def main():
    before, _, after = split_font_setup(CANONICAL, CANONICAL.read_text(encoding="utf-8"))
    updates = {}
    for filename in VARIANTS:
        path = SOURCE_DIR / filename
        current = path.read_text(encoding="utf-8")
        _, setup, _ = split_font_setup(path, current)
        synced = GENERATED_NOTICE + before + FONT_START + setup + FONT_END + after
        if synced != current:
            updates[path] = synced

    for path, synced in updates.items():
        path.write_text(synced, encoding="utf-8")
        print(f"Synced {path.name}")


if __name__ == "__main__":
    main()
