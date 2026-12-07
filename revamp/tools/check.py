"""Runs the Python in lesson files and compares it with the output the lesson shows.

    python revamp/tools/check.py content/lessons/binary-search.md [more.md ...]
        [--py PATH ...]     interpreters to run with (default: CHECK_PYTHONS env, ';'-separated,
                            else this interpreter)
        [--mypy PATH]       mypy executable for `mypy --strict` (default: CHECK_MYPY env; skipped if unset)
        [--keep DIR]        keep the extracted files in DIR/<slug>/

How a lesson is read, block by block:

- ```python whose first line is `# name.py` writes that file; `# name.py (continued)` appends to
  it; `# name.py (excerpt)` or `(sketch)` is shown only and never run. Paths may have folders.
- ```python whose first line starts with `>>>` is a REPL session: it is run as a doctest in the
  folder with the files written so far, so `>>> from search import find` works.
- ```text right after a run command is the expected output. The run command is the last
  `python name.py` in the prose or ```bash block since the previous ```text/```python block.
  A ```text block with no run command before it is reported as "not checked".
- Every file that was written is also run at least once, so a crash is never missed.
- Files written by the lessons in the front matter's `requires:` list (and their requires) are put
  in the folder first, so a lesson can import `rail.py` from an earlier lesson without repeating it.
  The lesson's own files win; borrowed files are not run on their own.

Comparison: trailing spaces and blank lines are ignored; a line that is just `...` matches any
number of lines; numbers followed by s / ms / µs / seconds are timings and match any number; a
shown traceback only needs its first and last lines to match. Each run is repeated with a second
PYTHONHASHSEED and must print the same thing (no hidden dependence on set or hash order).
"""
import argparse
import doctest
import hashlib
import io
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HEADER = re.compile(r'^#\s+([\w./-]+\.py)(?:\s+\((continued|excerpt|sketch)\))?\s*$')
RUN = re.compile(r'python3?\s+(?:-\S+\s+)*([\w./-]+\.py)')
TIMING = re.compile(r'\d[\d,]*(?:\.\d+)?\s*(?:µs|us|ms|s|seconds|second)\b')
FENCE = re.compile(r'^```(\w*)\n(.*?)^```\s*$', re.M | re.S)


def norm(text):
    lines = [TIMING.sub('#T', l.rstrip()) for l in text.replace('\r\n', '\n').split('\n')]
    while lines and not lines[-1]:
        lines.pop()
    while lines and not lines[0]:
        lines.pop(0)
    return lines


def matches(expected, actual):
    e, a = norm(expected), norm(actual)
    if e and e[0].startswith('Traceback'):
        return bool(a) and a[0] == e[0] and a[-1] == e[-1]

    def go(i, j):
        if i == len(e):
            return j == len(a)
        if e[i] == '...':
            return any(go(i + 1, k) for k in range(j, len(a) + 1))
        return j < len(a) and e[i] == a[j] and go(i + 1, j + 1)

    return go(0, 0)


def run(py, folder, script, seed):
    env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED=str(seed), PYTHONUTF8='1')
    env.pop('PYTHONPATH', None)
    p = subprocess.run([py, script], cwd=folder, capture_output=True, text=True, encoding='utf-8',
                       env=env, timeout=120)
    return p.stdout + p.stderr, p.returncode


def run_doctest(py, folder, source):
    """Run a REPL block as a doctest in a child interpreter so each Python version is used."""
    code = (
        'import doctest, sys\n'
        'sys.path.insert(0, ".")\n'
        f'src = {source!r}\n'
        'parser = doctest.DocTestParser()\n'
        'test = parser.get_doctest(src, {"__name__": "__main__"}, "lesson", "lesson", 0)\n'
        'runner = doctest.DocTestRunner(optionflags=doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE)\n'
        'runner.run(test)\n'
        'print("FAILED" if runner.failures else "PASSED", runner.tries)\n'
    )
    env = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONHASHSEED='0', PYTHONUTF8='1')
    p = subprocess.run([py, '-c', code], cwd=folder, capture_output=True, text=True, encoding='utf-8',
                       env=env, timeout=120)
    out = p.stdout + p.stderr
    return ('PASSED' in out.splitlines()[-1] if out.strip() else False), out


def lesson_files(path):
    """The files a lesson writes (final contents), ignoring excerpts and sketches."""
    text = pathlib.Path(path).read_text(encoding='utf-8')
    body = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.S)
    files = {}
    for m in FENCE.finditer(body):
        if m.group(1) != 'python':
            continue
        first, _, rest = m.group(2).partition('\n')
        h = HEADER.match(first)
        if not h or h.group(2) in ('excerpt', 'sketch'):
            continue
        if h.group(2) == 'continued' and h.group(1) in files:
            files[h.group(1)] = files[h.group(1)].rstrip('\n') + '\n\n' + rest
        else:
            files[h.group(1)] = m.group(2)
    return files


def borrowed_files(path, seen=None):
    """Files written by the lessons this one requires, nearest prerequisite first."""
    seen = seen if seen is not None else {pathlib.Path(path).stem}
    text = pathlib.Path(path).read_text(encoding='utf-8')
    m = re.search(r'^requires:\s*\[(.*?)\]', text, re.M)
    found = {}
    for slug in [x.strip() for x in m.group(1).split(',') if x.strip()] if m else []:
        if slug in seen:
            continue
        seen.add(slug)
        other = pathlib.Path(path).parent / f'{slug}.md'
        if not other.exists():
            continue
        for name, src in {**borrowed_files(other, seen), **lesson_files(other)}.items():
            found.setdefault(name, src)
    return found


def check(path, pythons, mypy, keep):
    text = pathlib.Path(path).read_text(encoding='utf-8')
    body = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.S)
    slug = pathlib.Path(path).stem
    folder = pathlib.Path(keep) / slug if keep else pathlib.Path(tempfile.mkdtemp(prefix=f'chk-{slug}-'))
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    files = {}
    ran = set()
    problems, notes = [], []
    pending_cmd = None
    pos = 0
    runs = doctests = 0
    mypy_done = set()

    borrowed = borrowed_files(path)

    def write_files():
        for name, src in {**borrowed, **files}.items():
            f = folder / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(src, encoding='utf-8', newline='\n')

    def type_check(script):
        if not mypy:
            return
        # Check the script being run (mypy follows its imports), so a class that a later
        # "(continued)" block finishes doesn't fail while an unrelated script runs.
        key = hashlib.sha1(repr((script, sorted(files.items()))).encode()).hexdigest()
        if key in mypy_done:
            return
        mypy_done.add(key)
        p = subprocess.run([mypy, '--strict', '--explicit-package-bases', '--no-error-summary', '--cache-dir', str(folder / '.mypy_cache'),
                            script], cwd=folder, capture_output=True, text=True)
        if p.returncode:
            problems.append(f'mypy --strict:\n{p.stdout.strip()}')

    for i, m in enumerate(FENCE.finditer(body)):
        lang, block = m.group(1), m.group(2)
        prose = body[pos:m.start()]
        pos = m.end()
        cmds = RUN.findall(prose)
        if cmds:
            pending_cmd = cmds[-1]
        if lang == 'bash':
            c = RUN.findall(block)
            if c:
                pending_cmd = c[-1]
            continue
        if lang == 'python':
            first = block.split('\n', 1)[0]
            if first.startswith('>>>'):
                write_files()
                for py in pythons:
                    ok, out = run_doctest(py, folder, block)
                    if not ok:
                        problems.append(f'REPL block {i} fails on {py}:\n{out.strip()}')
                doctests += 1
                pending_cmd = None
                continue
            h = HEADER.match(first)
            if not h:
                notes.append(f'python block {i} has no "# name.py" header: not run')
                continue
            name, flag = h.group(1), h.group(2)
            if flag in ('excerpt', 'sketch'):
                continue
            rest = block.split('\n', 1)[1] if '\n' in block else ''
            if flag == 'continued':
                if name not in files:
                    problems.append(f'block {i}: "{name} (continued)" before {name} was written')
                    continue
                files[name] = files[name].rstrip('\n') + '\n\n' + rest
            else:
                files[name] = block
            ran.discard(name)
            pending_cmd = None
            continue
        if lang == 'text':
            if not pending_cmd:
                notes.append(f'text block {i} not checked (no run command before it): '
                             f'{block.strip().splitlines()[0][:60] if block.strip() else ""}')
                continue
            script = pending_cmd
            if script not in files:
                problems.append(f'text block {i}: runs {script}, which the lesson never wrote')
                pending_cmd = None
                continue
            write_files()
            type_check(script)
            for py in pythons:
                out, code = run(py, folder, script, 0)
                if not matches(block, out):
                    problems.append(f'text block {i}: `python {script}` on {py} printed:\n{out.rstrip()}\n'
                                    f'--- but the lesson shows:\n{block.rstrip()}')
                    break
            out2, _ = run(pythons[0], folder, script, 1)
            if norm(out2) != norm(run(pythons[0], folder, script, 0)[0]):
                problems.append(f'text block {i}: output of {script} changes with PYTHONHASHSEED')
            ran.add(script)
            runs += 1
            pending_cmd = None

    write_files()
    for name in files:
        if name in ran or not name.endswith('.py'):
            continue
        type_check(name)
        for py in pythons:
            out, code = run(py, folder, name, 0)
            if code:
                problems.append(f'{name} exits with {code} on {py}:\n{out.rstrip()[-600:]}')
                break
    if not keep:
        shutil.rmtree(folder, ignore_errors=True)
    status = 'FAIL' if problems else 'ok'
    own = '\n'.join(files.values())
    used = sorted(n for n in borrowed if n not in files and n.endswith('.py') and re.search(
        rf'^\s*(?:from|import)\s+{re.escape(n[:-3].replace("/", "."))}\b', own, re.M))
    extra = f' (+ borrowed {", ".join(used)})' if used else ''
    print(f'[{status}] {slug}: {len(files)} files{extra}, {runs} checked outputs, {doctests} REPL blocks')
    for n in notes:
        print(f'   note: {n}')
    for p in problems:
        print('   ' + p.replace('\n', '\n   '))
    return not problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('lessons', nargs='+')
    ap.add_argument('--py', action='append')
    ap.add_argument('--mypy', default=os.environ.get('CHECK_MYPY'))
    ap.add_argument('--keep')
    a = ap.parse_args()
    pythons = a.py or [p for p in os.environ.get('CHECK_PYTHONS', '').split(';') if p] or [sys.executable]
    ok = all([check(l, pythons, a.mypy, a.keep) for l in a.lessons])
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
