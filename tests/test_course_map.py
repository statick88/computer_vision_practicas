"""Exercise the catalog checker through its public command-line interface."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / 'tests/check_course_map.py'
BASE = 'https://colab.research.google.com/github/statick88/computer_vision_practicas/blob/main/'


class CourseMapCLI(unittest.TestCase):
    def run_checker(self, change):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'tests').mkdir()
            shutil.copyfile(CHECK, root / 'tests/check_course_map.py')
            (root / 'docs').mkdir()
            (root / 'docs/coverage.md').touch()
            fixture = json.loads((ROOT / 'course-map.json').read_text())
            for unit in fixture['units']:
                for resource in unit['resources'].values():
                    path = root / resource['path']
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.touch()
                if unit.get('legacy_notebook'):
                    path = root / unit['legacy_notebook']
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.touch()
            change(fixture, root)
            (root / 'course-map.json').write_text(json.dumps(fixture), encoding='utf-8')
            return subprocess.run([sys.executable, 'tests/check_course_map.py'], cwd=root,
                                  capture_output=True, text=True, check=False)

    def test_catalog_passes(self):
        result = self.run_checker(lambda data, root: None)
        self.assertEqual(result.returncode, 0, result.stderr)
        units = json.loads((ROOT / 'course-map.json').read_text())['units']
        count = len({r['path'] for unit in units for r in unit['resources'].values()})
        self.assertEqual(result.stdout, f'OK: M00, 12 sesiones, 9 laboratorios y {count} notebooks del catálogo.\n')
        self.assertEqual(result.stderr, '')

    def test_missing_unit_fails(self):
        def change(data, root):
            data['units'] = [entry for entry in data['units'] if entry['id'] != 'S12']
        result = self.run_checker(change)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, 'ERROR: faltan unidades: S12\n')

    def test_unknown_lab_fails(self):
        def change(data, root):
            next(entry for entry in data['units'] if entry['id'] == 'S01')['labs'] = ['L99']
        result = self.run_checker(change)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, 'ERROR: S01: laboratorio desconocido L99\n')

    def test_wrong_colab_target_fails(self):
        def change(data, root):
            resource = next(entry for entry in data['units'] if entry['id'] == 'M00')['resources']['exercise']
            resource['colab_url'] = BASE + 'wrong.ipynb'
        result = self.run_checker(change)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, 'ERROR: M00/exercise: enlace Colab no coincide con la ruta local\n')


if __name__ == '__main__':
    unittest.main()
