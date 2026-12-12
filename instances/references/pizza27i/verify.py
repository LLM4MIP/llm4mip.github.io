"""Verify package integrity, the complete original witness, and the exact dual proof.

Python standard library only. Verification does not publish or modify this package.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import zipfile

ROOT = Path(__file__).resolve().parent
MODEL_SHA256 = 'ce38eec5dc17432b26bc025353a6b5027863a72ecd5f572e122e0c3859122bef'
SOLUTION_SHA256 = '33104c219c26ca59ecda3e96bf3e530f2ee968bbd030bf34536582047866ec52'


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def relative_path(name):
    if not isinstance(name, str) or not name or '\\' in name or ':' in name or '\x00' in name:
        raise ValueError(f'Unsafe relative path: {name!r}')
    parts = name.split('/')
    path = PurePosixPath(name)
    if path.is_absolute() or any(part in ('', '.', '..') for part in parts):
        raise ValueError(f'Unsafe relative path: {name!r}')
    devices = {'CON', 'PRN', 'AUX', 'NUL'} | {f'{prefix}{i}' for prefix in ('COM', 'LPT') for i in range(1, 10)}
    if any(part.endswith(('.', ' ')) or part.split('.')[0].upper() in devices
           or any(character in part for character in '<>"|?*') for part in parts):
        raise ValueError(f'Unsafe Windows path alias: {name!r}')
    return path


def check_manifest():
    manifest_path = ROOT / 'package_files.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    expected = set()
    folded = set()
    for entry in manifest['files']:
        name = str(relative_path(entry['path']))
        if name == 'package_files.json' or name.casefold() in folded:
            raise ValueError(f'Duplicate or self-referential manifest entry: {name}')
        expected.add(name)
        folded.add(name.casefold())
        path = ROOT.joinpath(*PurePosixPath(name).parts)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'Missing or non-regular package file: {name}')
        if not path.resolve().is_relative_to(ROOT):
            raise ValueError(f'Package path escapes its root: {name}')
        if path.stat().st_size != entry['bytes'] or sha256(path) != entry['sha256']:
            raise ValueError(f'Package integrity mismatch: {name}')
    actual = set()
    for path in ROOT.rglob('*'):
        if path.is_symlink():
            raise ValueError(f'Symlink is not permitted: {path}')
        if path.is_file() and path != manifest_path:
            actual.add(path.relative_to(ROOT).as_posix())
    if actual != expected:
        raise ValueError(f'Unexpected or missing files: {sorted(actual ^ expected)}')
    return manifest, sha256(manifest_path)


def safe_extract(archive, destination):
    destination = destination.resolve()
    entries = []
    names = set()
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None:
            raise ValueError('ZIP CRC check failed')
        for info in bundle.infolist():
            name = info.filename[:-1] if info.is_dir() else info.filename
            relative = relative_path(name)
            if str(relative).casefold() in names:
                raise ValueError(f'Duplicate ZIP path: {name}')
            names.add(str(relative).casefold())
            mode = info.external_attr >> 16
            if stat.S_ISLNK(mode) or stat.S_IFMT(mode) not in (0, stat.S_IFREG, stat.S_IFDIR):
                raise ValueError(f'Non-regular ZIP entry: {name}')
            target = destination.joinpath(*relative.parts)
            if not target.resolve().is_relative_to(destination):
                raise ValueError(f'ZIP path escapes extraction directory: {name}')
            entries.append((info, target))
        # Validate every path before creating any file.
        for info, target in entries:
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(info) as source, target.open('xb') as output:
                shutil.copyfileobj(source, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='Optional receipt outside the package directory')
    parser.add_argument('--tmp-dir', type=Path, help='Optional parent for temporary extraction')
    args = parser.parse_args()
    if args.out and args.out.resolve().is_relative_to(ROOT):
        parser.error('--out must be outside the package directory to preserve its manifest')
    start = time.time()
    manifest, manifest_hash = check_manifest()
    # Avoid producing unlisted __pycache__ files in the verified package.
    sys.dont_write_bytecode = True
    checker_path = ROOT / 'scripts/fresh_streaming_check.py'
    spec = importlib.util.spec_from_file_location('frozen_original_checker', checker_path)
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    point = checker.verify(
        ROOT / 'input/pizza27i.mps.gz', ROOT / 'solution/best.sol.gz',
        sparse=False, tolerance='0', expected_model_sha256=MODEL_SHA256,
    )
    assert point['exact_zero'] and point['objective_fraction'] == '701882'
    assert point['omitted_as_zero'] == 0
    assert point['decompressed_solution_sha256'] == SOLUTION_SHA256
    temp_parent = args.tmp_dir.resolve() if args.tmp_dir else Path(tempfile.gettempdir()).resolve()
    temp_parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='pizza27i_publication_verify_', dir=temp_parent) as folder:
        temporary = Path(folder).resolve()
        assert temporary.is_relative_to(temp_parent) and temporary != temp_parent
        extracted = temporary / 'dual'
        extracted.mkdir()
        safe_extract(ROOT / 'artifacts/research_dual.zip', extracted)
        replay_path = temporary / 'dual_replay.json'
        environment = os.environ.copy()
        environment.update(TMP=str(temporary), TEMP=str(temporary), TMPDIR=str(temporary),
                           OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
                           PYTHONDONTWRITEBYTECODE='1')
        completed = subprocess.run(
            [sys.executable, '-I', str(extracted / 'scripts/pizza27_dual_replay.py'),
             '--out', str(replay_path)],
            cwd=extracted, env=environment, capture_output=True, text=True,
            timeout=600, check=True,
        )
        dual = json.loads(replay_path.read_text(encoding='utf-8'))
        assert dual['passed'] and dual['optimality_proved'] and dual['exact_optimum'] == '701882'
        assert dual['original_primal']['exact_zero']
        assert dual['original_primal']['model_sha256'] == MODEL_SHA256
        assert dual['original_primal']['solution_sha256'] == SOLUTION_SHA256
        replay_hash = sha256(replay_path)
    receipt = {
        'passed': True, 'instance': 'pizza27i', 'exact_optimum': '701882',
        'manifest_sha256': manifest_hash, 'manifest_files_verified': len(manifest['files']),
        'source_model_sha256': MODEL_SHA256, 'solution_sha256': SOLUTION_SHA256,
        'complete_original_witness': point, 'dual_replay_passed': True,
        'dual_replay_sha256': replay_hash, 'dual_replay_stdout': completed.stdout.strip(),
        'solver_required': False, 'published': False, 'elapsed_seconds': time.time() - start,
    }
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: receipt[key] for key in
                     ['passed', 'instance', 'exact_optimum', 'manifest_sha256',
                      'manifest_files_verified', 'solver_required', 'published', 'elapsed_seconds']}))


if __name__ == '__main__':
    main()
