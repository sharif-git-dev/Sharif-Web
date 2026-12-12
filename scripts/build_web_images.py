"""Make the light WebP images the site ships. Run from the project root:

    python scripts/build_web_images.py

Needs Pillow. Originals in src/assets are read, never changed. After adding a
project or changing its cover or first gallery image, update CARDS and rerun.
"""
from pathlib import Path
from PIL import Image

ASSETS = Path("src/assets")
PROJECTS = ASSETS / "Project_img"
OUT = ASSETS / "web"

# slug: (cover, first gallery image). Project cards show both, layered.
CARDS = {
    "Civic-Sol": ("CivicSol/opportunities-light.jpg", "CivicSol/laws-light.jpg"),
    "JobApply": ("JobApply/tailor.jpg", "JobApply/search.jpg"),
    "WhisperLM": ("WhisperLM/home.jpg", "WhisperLM/features.jpg"),
    "Immigration-PathFinder": ("ImmigrationPathFinder/results-ai.jpg", "ImmigrationPathFinder/pathway-options.jpg"),
    "Sorcero": ("Sorcero/IPM/(1).png", "Sorcero/IPM/(2).png"),
    "Adeptia": ("ThumbnailSources/Adeptia/design.jpg", "ThumbnailSources/Adeptia/discovery.jpg"),
    "Yh-h": ("ThumbnailSources/YHH/view-4.webp", "ThumbnailSources/YHH/view-1.webp"),
    "Ekhtibary": ("ThumbnailSources/Ekhtibary/view-1.webp", "ThumbnailSources/Ekhtibary/view-2.webp"),
    "SOLBooks": ("Curated/solbooks-overview.jpg", "Curated/solbooks-onboarding.jpg"),
    "J-Tak": ("JTak/cover.png", "Curated/jtak-app-and-landing.jpg"),
    "Speed-of-Light": ("Curated/speed-of-light-home-services.jpg", "Curated/speed-of-light-articles.jpg"),
}

# Case-study images over 180 KB: same pixel size, lighter format.
FULL = {
    "jobapply-tailor": "JobApply/tailor.jpg",
    "sorcero-ipm": "Sorcero/IPM/(1).png",
    "sorcero-article": "Sorcero/IPM/(2).png",
    "jtak-cover": "JTak/cover.png",
    "jtak-app-and-landing": "Curated/jtak-app-and-landing.jpg",
    "speed-of-light-home": "Curated/speed-of-light-home-services.jpg",
    "speed-of-light-articles": "Curated/speed-of-light-articles.jpg",
}

# name: (source, max size). Avatars show at 48px, the portrait at up to 322px.
PEOPLE = {
    "portrait": ("image.png", (322, 362)),
    "avatar-husam": ("husam.png", (160, 180)),
    "avatar-johnny": ("johnny.jpg", (160, 160)),
}


def save(source, name, box=None, quality=82):
    with Image.open(source) as image:
        image = image.convert("RGBA" if "A" in image.getbands() or "transparency" in image.info else "RGB")
        if box:
            image.thumbnail(box, Image.LANCZOS)  # never enlarges
        target = OUT / f"{name}.webp"
        target.parent.mkdir(parents=True, exist_ok=True)
        image.save(target, "WEBP", quality=quality, method=6)
    before, after = source.stat().st_size // 1024, target.stat().st_size // 1024
    print(f"{target.as_posix():58} {before:4} KB -> {after:4} KB  {image.size}")


for slug, (cover, support) in CARDS.items():
    save(PROJECTS / cover, f"cards/{slug}-cover", (960, 720))
    save(PROJECTS / support, f"cards/{slug}-support", (800, 600), 76)
for name, source in FULL.items():
    save(PROJECTS / source, f"full/{name}", quality=88)
for name, (source, box) in PEOPLE.items():
    save(ASSETS / source, f"people/{name}", box, 86)
