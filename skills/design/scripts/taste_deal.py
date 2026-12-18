#!/usr/bin/env python3
"""Run Taste's palette and typography dealer in an isolated directory."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import library


def main(arguments):
    entry = library.catalog()['taste']
    root = library.library_root() / 'taste' / entry['commit']
    library.verify(root, entry)
    node_version = subprocess.check_output(['node', '--version'], text=True).strip()
    if int(node_version.lstrip('v').split('.')[0]) < 22:
        raise ValueError('Taste requires Node.js 22 or later on PATH')

    arguments = arguments.copy()
    if '--history' in arguments:
        index = arguments.index('--history') + 1
        if index == len(arguments) or arguments[index].startswith('--'):
            raise ValueError('--history requires a path')
        arguments[index] = str(Path(arguments[index]).absolute())
    else:
        arguments.extend(['--history', str(Path('.taste-skill/history.json').absolute())])

    env = os.environ.copy()
    # Keep the upstream release immutable, including its recent-deals file.
    recent = env.get('TASTE_SKILL_RECENT') or '.taste-skill/recent.json'
    env['TASTE_SKILL_RECENT'] = 'off' if recent == 'off' else str(Path(recent).absolute())
    # Taste writes its finish gate marker even when --no-record is set.
    with tempfile.TemporaryDirectory(prefix='design-taste-') as scratch:
        command = ['node', str(root / 'skills/taste-skill/scripts/start.mjs'), 'deal', *arguments]
        return subprocess.run(command, cwd=scratch, env=env).returncode


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
