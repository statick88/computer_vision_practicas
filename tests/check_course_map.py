"""Validate the cross-references and local notebook links in the course catalog."""
import json
from pathlib import Path, PurePosixPath
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
COLAB = 'https://colab.research.google.com/github/statick88/computer_vision_practicas/blob/main/'
SESSIONS = {f'S{n:02}' for n in range(1, 13)}
LABS = {f'L{n:02}' for n in range(1, 10)}
EXPECTED = {'M00'} | SESSIONS | LABS


def local_file(path, label, suffix):
    relative = PurePosixPath(path)
    local = ROOT / relative
    if (relative.is_absolute() or '..' in relative.parts or relative.suffix != suffix
            or not local.resolve().is_relative_to(ROOT) or not local.is_file()):
        raise ValueError(f'{label}: archivo local inválido: {path}')
    return relative.as_posix()


def check(data):
    if data['schema_version'] != 1:
        raise ValueError('versión del manifiesto no reconocida')
    local_file(data['coverage_index'], 'coverage_index', '.md')
    units = data['units']
    ids = [unit['id'] for unit in units]
    seen = set(ids)
    if len(ids) != len(seen):
        raise ValueError('hay identificadores de unidad duplicados')
    if missing := EXPECTED - seen:
        raise ValueError('faltan unidades: ' + ', '.join(sorted(missing)))
    if unexpected := seen - EXPECTED:
        raise ValueError('unidades desconocidas: ' + ', '.join(sorted(unexpected)))

    notebooks = set()
    by_id = {unit['id']: unit for unit in units}
    for unit in units:
        uid = unit['id']
        for lab in unit['labs']:
            if lab not in LABS:
                raise ValueError(f'{uid}: laboratorio desconocido {lab}')
            if uid not in by_id[lab]['prerequisites']:
                raise ValueError(f'{uid}: relación con {lab} no recíproca')
        if uid in LABS:
            for session in unit['prerequisites']:
                if session not in SESSIONS or uid not in by_id[session]['labs']:
                    raise ValueError(f'{uid}: relación con {session} no recíproca')
        if legacy := unit.get('legacy_notebook'):
            local_file(legacy, uid, '.ipynb')
        for role, resource in unit['resources'].items():
            label = f'{uid}/{role}'
            path = local_file(resource['path'], label, '.ipynb')
            if resource['colab_url'] != COLAB + quote(path, safe='/'):
                raise ValueError(f'{label}: enlace Colab no coincide con la ruta local')
            notebooks.add(path)
    return len(notebooks)


def main():
    try:
        data = json.loads((ROOT / 'course-map.json').read_text(encoding='utf-8'))
        count = check(data)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 1
    print(f'OK: M00, 12 sesiones, 9 laboratorios y {count} notebooks del catálogo.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
