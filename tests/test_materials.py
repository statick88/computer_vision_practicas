"""Test the material checker as a command, without touching the course tree."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
IDS = ['M00', *(f'S{n:02}' for n in range(1, 13)), *(f'L{n:02}' for n in range(1, 10))]
HEADER = '| Actividad | Entregable | Evidencia de logro | Peso |'


class MaterialCLI(unittest.TestCase):
    def run_checker(self, *, omit_row=None, omit_guide=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'tests').mkdir()
            (root / 'docs/materials').mkdir(parents=True)
            shutil.copyfile(ROOT / 'tests/check_materials.py', root / 'tests/check_materials.py')
            units = []
            sections = []
            for uid in IDS:
                unit = {'id': uid, 'ebook': {'path': f'{uid}.qmd'}}
                if uid != omit_guide:
                    unit['guide'] = 'docs/materials/fixture.md'
                units.append(unit)
                section = (f'## {uid} — Material\n\n**Fuente:** `{uid}.qmd`\n\n'
                           '**Ejemplo y práctica:** Comparar dos mediciones.\n\n'
                           f'**Matriz de entrega:**\n\n{HEADER}\n|---|---|---|---|\n')
                if uid != omit_row:
                    section += '| Comparar | Registro | Valores explicados | No indicado |\n'
                sections.append(section)
            (root / 'course-map.json').write_text(json.dumps({'units': units}), encoding='utf-8')
            (root / 'docs/materials/fixture.md').write_text('\n'.join(sections), encoding='utf-8')
            return subprocess.run([sys.executable, 'tests/check_materials.py'], cwd=root,
                                  capture_output=True, text=True, check=False)

    def test_all_units_with_matrices_pass(self):
        result = self.run_checker()
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (0, 'OK: 22 guías y matrices; M00, 12 sesiones y 9 laboratorios.\n', ''))

    def test_missing_guide_is_reported(self):
        result = self.run_checker(omit_guide='S02')
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (1, '', 'ERROR: S02: falta la ruta de la guía\n'))

    def test_matrix_without_deliverables_is_rejected(self):
        result = self.run_checker(omit_row='L09')
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (1, '', 'ERROR: L09: la matriz no tiene filas de entrega\n'))


if __name__ == '__main__':
    unittest.main()
