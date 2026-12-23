"""Check that every course unit links to a source-backed guide and submission matrix."""
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
IDS = {'M00', *(f'S{n:02}' for n in range(1, 13)), *(f'L{n:02}' for n in range(1, 10))}
HEADING = re.compile(r'^## ([MSL]\d{2}) — .+\s*$', re.MULTILINE)
HEADER = '| Actividad | Entregable | Evidencia de logro | Peso |'
SEPARATOR = re.compile(r'^\|(?:\s*:?-{3,}:?\s*\|){4}$')


def read_sections(path):
    text = path.read_text(encoding='utf-8')
    headings = list(HEADING.finditer(text))
    sections = {}
    for i, heading in enumerate(headings):
        uid = heading[1]
        if uid in sections:
            raise ValueError(f'{uid}: encabezado repetido en {path.relative_to(ROOT)}')
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        sections[uid] = text[heading.end():end]
    return sections


def check_unit(uid, unit, cache):
    if not unit.get('guide'):
        raise ValueError(f'{uid}: falta la ruta de la guía')
    relative = PurePosixPath(unit['guide'])
    if (relative.parts[:2] != ('docs', 'materials') or '..' in relative.parts
            or relative.suffix != '.md'):
        raise ValueError(f'{uid}: ruta de guía inválida')
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT / 'docs/materials') or not path.is_file():
        raise ValueError(f'{uid}: no se encontró la guía {relative}')
    if path not in cache:
        cache[path] = read_sections(path)
    if uid not in cache[path]:
        raise ValueError(f'{uid}: falta el encabezado en {relative}')
    section = cache[path][uid]
    sources = [line for line in section.splitlines() if line.startswith('**Fuente:**')]
    if not any(unit['ebook']['path'] in line for line in sources):
        raise ValueError(f'{uid}: la fuente no coincide con el eBook')
    if '**Ejemplo y práctica:**' not in section:
        raise ValueError(f'{uid}: falta la guía de ejemplo y práctica')
    matrix = section.partition('**Matriz de entrega:**')[2]
    lines = [line.strip() for line in matrix.strip().splitlines()]
    if len(lines) < 2 or lines[0] != HEADER or not SEPARATOR.fullmatch(lines[1]):
        raise ValueError(f'{uid}: encabezado de matriz inválido')
    rows = 0
    for line in lines[2:]:
        if not line.startswith('|'):
            break
        cells = re.split(r'(?<!\\)\|', line[1:-1])
        if not line.endswith('|') or len(cells) != 4 or not all(cell.strip() for cell in cells):
            raise ValueError(f'{uid}: fila de matriz inválida')
        rows += 1
    if not rows:
        raise ValueError(f'{uid}: la matriz no tiene filas de entrega')


def main():
    try:
        data = json.loads((ROOT / 'course-map.json').read_text(encoding='utf-8'))
        by_id = {unit['id']: unit for unit in data['units']}
        if set(by_id) != IDS or len(by_id) != len(data['units']):
            raise ValueError('la cobertura debe incluir M00, S01–S12 y L01–L09 sin duplicados')
        cache = {}
        for uid, unit in by_id.items():
            check_unit(uid, unit, cache)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        return 1
    print('OK: 22 guías y matrices; M00, 12 sesiones y 9 laboratorios.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
