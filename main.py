"""Emit the snack-heist guard portrait to the contest output folder."""

import shutil
from pathlib import Path


def locate_snack_portrait() -> Path:
    portrait_beside_script = Path(__file__).resolve().with_name("entry.png")
    if not portrait_beside_script.is_file():
        raise FileNotFoundError(f"missing portrait: {portrait_beside_script}")
    return portrait_beside_script


def emit_guard_portrait(portrait_source: Path) -> Path:
    output_directory = Path("/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    delivered_portrait = output_directory / "entry.png"
    shutil.copyfile(portrait_source, delivered_portrait)
    return delivered_portrait


def run_snack_heist_delivery() -> None:
    emit_guard_portrait(locate_snack_portrait())


if __name__ == "__main__":
    run_snack_heist_delivery()
