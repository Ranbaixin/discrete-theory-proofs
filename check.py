#!/usr/bin/env python3
"""Verify this software inventory in a clean checkout. Python 3.10+. Fully offline."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify():
    files = {}
    for p in ROOT.rglob('*'):
        name = p.relative_to(ROOT).as_posix()
        if name.split('/')[0] == '.git':
            continue
        check(not p.is_symlink() and not re.search(r'[\x00-\x1f\\:]', name), name)
        if p.is_dir():
            continue
        check(p.is_file(), name)
        files[name] = p.read_bytes()
    expected = ''.join(
        hashlib.sha256(data).hexdigest() + '  ' + name + '\n'
        for name, data in sorted(files.items()) if name != 'SHA256SUMS')
    check(files['SHA256SUMS'] == expected.encode(), 'file set or digest differs')
    info = json.loads(files['CONTENTS.json'])
    labels = {p.split('/')[1] for p in files if p.startswith('components/')}
    check(set(info['origins']) == labels, 'origin set')
    for label, source in info['origins'].items():
        prefix = 'components/' + label + '/'
        check(sum(k.startswith(prefix) for k in files) == source['count'], label)
        check(re.fullmatch('[0-9a-f]{40}', source['revision']), label)
        check(prefix + 'README.md' in files, label)
    seen = set()
    for project in info.get('projects', []):
        base = project['directory']+'/'
        check(base.startswith('components/') and '..' not in base.split('/'), base)
        config = json.loads(files[base+'comparator.json'])
        check(set(config['permitted_axioms']) == {'Classical.choice', 'propext', 'Quot.sound'}, base)
        check(files[base+'lean-toolchain'].decode().strip() == project['lean'], base)
        packages = json.loads(files[base+'lake-manifest.json'])['packages']
        check([p['rev'] for p in packages if p['name'] == 'mathlib'] == [project['mathlib']], base)
        check(config['solution_module'] == project['solution_module'], base)
        for module in [config['challenge_module'], config['solution_module']]:
            check(base + module.replace('.', '/') + '.lean' in files, module)
        check(sorted(config['theorem_names']) == sorted(project['declarations']), base)
        for name, decl in project['declarations'].items():
            check(name not in seen and set(decl['axioms']) <= set(config['permitted_axioms']), name)
            seen.add(name)
        print(project['directory'], '-> lake build', config['solution_module'])
    check(len(seen) == info.get('target_count', 0), 'target count')
    print('Inventory verified:', len(files), 'files in', info['tag'])
    print('This check does not execute Lean or the component experiments.')


if __name__ == '__main__':
    verify()
