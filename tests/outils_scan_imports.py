import ast, os, sys
racine = sys.argv[1]
def noms_module(path):
    t = ast.parse(open(path, encoding='utf-8').read())
    n = set()
    for x in t.body:
        if isinstance(x, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)): n.add(x.name)
        elif isinstance(x, ast.Assign):
            for c in x.targets:
                for e in ast.walk(c):
                    if isinstance(e, ast.Name): n.add(e.id)
        elif isinstance(x, (ast.AnnAssign,)) and isinstance(x.target, ast.Name): n.add(x.target.id)
        elif isinstance(x, (ast.Import, ast.ImportFrom)):
            for a in x.names: n.add((a.asname or a.name).split('.')[0])
        elif isinstance(x, (ast.If, ast.Try)):
            for e in ast.walk(x):
                if isinstance(e, (ast.FunctionDef, ast.ClassDef)): n.add(e.name)
                if isinstance(e, ast.Name) and isinstance(e.ctx, ast.Store): n.add(e.id)
                if isinstance(e, (ast.Import, ast.ImportFrom)):
                    for a in e.names: n.add((a.asname or a.name).split('.')[0])
    return n
cibles = {m: noms_module(os.path.join(racine, m + '.py')) for m in ('models', 'utils')}
fichiers = [os.path.join(racine, 'app.py')] + [os.path.join(d, f) for base in ('sections', 'egalyx') for d, _, fs in os.walk(os.path.join(racine, base)) for f in fs if f.endswith('.py')]
from collections import defaultdict
manq = defaultdict(list)
for f in fichiers:
    try: t = ast.parse(open(f, encoding='utf-8').read())
    except Exception as e: print('PARSE', f, e); continue
    for e in ast.walk(t):
        if isinstance(e, ast.ImportFrom) and e.module in cibles and e.level == 0:
            for a in e.names:
                if a.name != '*' and a.name not in cibles[e.module]:
                    manq[(e.module, a.name)].append(f"{os.path.relpath(f, racine)}:{e.lineno}")
for (m, n), l in sorted(manq.items()):
    print(f"{m}.{n}: {len(l)} -> {', '.join(l[:6])}")
