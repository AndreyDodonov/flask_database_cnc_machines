# Служебная утилитка для упаковки в архив без лишних папк
from datetime import datetime
from pathlib import Path
import zipfile

ROOT_DIR = Path(__file__).resolve().parent
DIST_DIR = ROOT_DIR / 'dist'

# Имена папок и файлов, которые не кладём в архив
EXCLUDE_DIRS = {
    'venv',
    '.venv',
    '__pycache__',
    '.pytest_cache',
    '.git',
    'dist',
}

EXCLUDE_FILES = {
    'machines.db',
}

EXCLUDE_SUFFIXES = {
    '.pyc',
    '.pyo',
}


def should_exclude(path: Path, root: Path) -> bool:
    rel_parts = path.relative_to(root).parts
    if any(part in EXCLUDE_DIRS for part in rel_parts):
        return True
    if path.name in EXCLUDE_FILES:
        return True
    if path.suffix in EXCLUDE_SUFFIXES:
        return True
    return False


def make_archive(output_path: Path | None = None) -> Path:
    DIST_DIR.mkdir(exist_ok=True)
    if output_path is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = DIST_DIR / f'{ROOT_DIR.name}_{timestamp}.zip'

    with zipfile.ZipFile(output_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(ROOT_DIR.rglob('*')):
            if not file_path.is_file():
                continue
            if should_exclude(file_path, ROOT_DIR):
                continue
            arcname = Path(ROOT_DIR.name) / file_path.relative_to(ROOT_DIR)
            zf.write(file_path, arcname.as_posix())

    return output_path


if __name__ == '__main__':
    archive = make_archive()
    print(f'Архив создан: {archive}')