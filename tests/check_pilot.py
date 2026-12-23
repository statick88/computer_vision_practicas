"""Validate the pilot notebooks in fresh CPU kernels, without saving outputs."""
import json
import os
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://colab.research.google.com/github/statick88/computer_vision_practicas/blob/main/'
os.environ['MPLBACKEND'] = 'module://matplotlib_inline.backend_inline'


def main():
    manifest = json.loads((ROOT / 'course-map.json').read_text())
    paths = {}
    for unit in manifest['units']:
        for resource in unit.get('resources', {}).values():
            relative = resource['path']
            if Path(relative).parts[:1] != ('pilot',):
                continue
            assert resource['colab_url'] == BASE + relative, relative
            paths[relative] = resource['colab_url']
    assert set(paths) == {str(p.relative_to(ROOT)) for p in (ROOT / 'pilot').glob('*.ipynb')}
    for relative, url in sorted(paths.items()):
        notebook = nbformat.read(ROOT / relative, as_version=4)
        nbformat.validate(notebook)
        assert f'[Abrir en Colab]({url})' in notebook.cells[0].source
        code = [c for c in notebook.cells if c.cell_type == 'code']
        assert all(c.execution_count is None and not c.outputs for c in code)
        assert sum('install' in c.metadata.get('tags', []) for c in code) == 1
        for c in code:
            if 'student' in c.metadata.get('tags', []):
                assert 'TODO' in c.source
                assert all(not row.strip() or row.lstrip().startswith('#') for row in c.source.splitlines())
        demo = relative.endswith('/color_example.ipynb')
        assert demo or any('student' in c.metadata.get('tags', []) for c in code)
        notebook.cells = [c for c in notebook.cells if 'install' not in c.metadata.get('tags', [])]
        result = NotebookClient(notebook, timeout=45, kernel_name='python3').execute(cwd=ROOT)
        outputs = [o for c in result.cells if c.cell_type == 'code' for o in c.outputs]
        text = ''.join(o.text for o in outputs if o.output_type == 'stream' and o.name == 'stdout')
        assert 'Python ' in text and 'OpenCV ' in text
        if demo:
            assert 'Forma BGR/RGB: (32, 32, 3) (32, 32, 3)' in text
            assert 'Píxel BGR/RGB: (0, 0, 255) (255, 0, 0)' in text
            assert any('image/png' in o.get('data', {}) for o in outputs), relative
        else:
            assert not any('image/png' in o.get('data', {}) for o in outputs), relative
        assert not [o for o in outputs if o.output_type == 'stream' and o.name == 'stderr'], relative
        print(f'OK {relative}: {"ejecución completa y figura" if demo else "inicio limpio; TODO sin resolver"}')
    print(f'OK {len(paths)} notebooks; enlaces comprobados contra rutas locales, no contra Colab.')


if __name__ == '__main__':
    main()
