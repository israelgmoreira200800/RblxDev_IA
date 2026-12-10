"""Read-only inventory of local RELICS and reference files."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog"
RELICS = Path(r"C:\Users\israe\Documents\RELICS")
DOWNLOADS = Path(r"C:\Users\israe\Downloads")

PLACE_SOURCES = [
    ("RELICS live local file", RELICS / "RELICS_VisualSlice.rbxl", "primary", "Inspect open Studio instance before editing"),
    ("Movement R15", DOWNLOADS / "Advanced R15 Movement System.rbxl", "reference", "Inspect before reuse"),
    ("Movement dynamic V4.1", DOWNLOADS / "Advanced Dynamic Movement System V4.1 (1).rbxl", "reference", "Inspect before reuse"),
    ("VFX showcase", DOWNLOADS / "workspace" / "place 16717535224 Mostrurio de VFX.rbxl", "reference", "Inspect before reuse"),
    ("VFX unius", DOWNLOADS / "workspace" / "place 91622488851967 uniusvfx.rbxl", "reference", "Inspect before reuse"),
    ("Training fields", DOWNLOADS / "workspace" / "place 139672975399069 Campos de Treinamento.rbxl", "reference", "Inspect before reuse"),
    ("rickdev", DOWNLOADS / "rickdev.rbxl", "reference", "Origin and permission unverified"),
    ("Combat VFX pack", DOWNLOADS / "100+ Combat VFX Pack.rbxm", "reference", "Origin and permission unverified; inspect scripts"),
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    OUT.mkdir(exist_ok=True)
    sources = []
    for name, path, role, note in PLACE_SOURCES:
        sources.append({
            "name": name, "path": str(path), "role": role, "exists": path.is_file(),
            "bytes": path.stat().st_size if path.is_file() else None,
            "sha256": sha256(path) if path.is_file() else None, "note": note,
            "inspection": "filename and file hash only; DataModel review pending",
        })
    (OUT / "place-sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    assets = []
    for folder, patterns, kind in [
        (RELICS / "AnimationExports", ("*.rbxm",), "animation-export"),
        (RELICS / "models", ("*.blend", "*.fbx"), "model-source-or-export"),
        (RELICS / "vfx", ("*.png",), "vfx-image"),
    ]:
        if not folder.is_dir():
            continue
        for pattern in patterns:
            for path in folder.rglob(pattern):
                assets.append({"kind": kind, "path": str(path), "bytes": path.stat().st_size,
                               "sha256": sha256(path), "source": "RELICS local files",
                               "permission_status": "check asset ownership in Studio"})
    assets.sort(key=lambda row: row["path"].lower())
    with (OUT / "local-assets.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=["kind", "path", "bytes", "sha256", "source", "permission_status"])
        writer.writeheader()
        writer.writerows(assets)

    ids = []
    id_file = RELICS / "vfx" / "combat" / "asset_ids.txt"
    if id_file.is_file():
        for line in id_file.read_text(encoding="utf-8-sig").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split(maxsplit=2)
            if len(parts) >= 2 and parts[1].isdigit():
                ids.append({"name": parts[0], "asset_id": parts[1], "note": parts[2] if len(parts) > 2 else "",
                            "source": str(id_file), "runtime_permission_checked": False})
    (OUT / "asset-ids.json").write_text(json.dumps(ids, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"CATALOG_OK places={len(sources)} available={sum(s['exists'] for s in sources)} local_assets={len(assets)} ids={len(ids)}")


if __name__ == "__main__":
    main()
