"""Load unmodified released modules using the pinned upstream tau2 primitives.

Only in-memory Canvas/analytics toolkits are admitted. No HTTP backend, shell,
code execution, external messaging or shared artifact workspace is registered.
This is a session adapter, not a second agent runner.
"""
from functools import lru_cache
import hashlib
import ast
import json
from pathlib import Path
import sys
from types import ModuleType

ROOT = Path(__file__).resolve().parent
NAMESPACE = '_sarj_teacharena_tau2'


def _package(name, path):
    module = ModuleType(name)
    module.__path__ = [str(path)]
    sys.modules[name] = module
    return module


def _load(name, path, *, predicates=False, package=False):
    module = ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = name if package else name.rpartition('.')[0]
    tree = ast.parse(path.read_text(), filename=str(path))
    # Namespace imports only: all executed tool/DB/predicate bodies stay unchanged.
    # Predicate APIs used here take plain call sequences, not tau2 Message objects.
    if predicates:
        tree.body = [n for n in tree.body if not (isinstance(n,ast.ImportFrom) and n.module and n.module.startswith('tau2.'))]
        tree.body.insert(1 if isinstance(tree.body[0],ast.Expr) else 0,
                         ast.ImportFrom(module='__future__',names=[ast.alias(name='annotations')],level=0))
    for node in ast.walk(tree):
        if isinstance(node,ast.ImportFrom) and node.module and node.module.startswith('tau2'):
            node.module = NAMESPACE+node.module[4:]
    sys.modules[name] = module
    exec(compile(ast.fix_missing_locations(tree), str(path), 'exec'), module.__dict__)
    return module


@lru_cache(maxsize=1)
def modules():
    manifest = json.loads((ROOT / 'source_manifest.json').read_text())
    for item in manifest['artifacts']:
        if hashlib.sha256((ROOT/'source'/item['path']).read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('Changed pinned TeachArena artifact: '+item['path'])
    core = ROOT/'tau2_primitives'
    for item in json.loads((core/'manifest.json').read_text())['artifacts']:
        if hashlib.sha256((core/item['path']).read_bytes()).hexdigest() != item['sha256']:
            raise ValueError('Changed pinned tau2 primitive: '+item['path'])
    # Load only the real upstream primitives. Never install a second runner or
    # shadow an application's tau2 installation. Root entrypoints are not used.
    base = core/'src/tau2'
    _package(NAMESPACE, base)
    _package(NAMESPACE+'.environment',base/'environment')
    _package(NAMESPACE+'.utils',base/'utils')
    for name in ('utils.utils','utils.io_utils','utils.pydantic_utils','utils'):
        path=base/(name.replace('.','/')+'.py') if name!='utils' else base/'utils/__init__.py'
        _load(NAMESPACE+'.'+name,path,package=name=='utils')
    for name in ('db','tool','toolkit'):
        _load(NAMESPACE+'.environment.'+name,base/'environment'/f'{name}.py')
    _package(NAMESPACE+'.domains',ROOT/'source/runtime/tau2/domains')
    for part in ('tutoring', 'canvas_tutoring', 'edu_agent', 'edu_agent.tools'):
        _package(NAMESPACE+'.domains.'+part,ROOT/'source/runtime/tau2/domains'/part.replace('.','/'))
    for part in ('tutoring.utils','tutoring.data_model','canvas_tutoring.data_model'):
        _load(NAMESPACE+'.domains.'+part,ROOT/'source/runtime/tau2/domains'/(part.replace('.','/')+'.py'))
    db = _load(NAMESPACE+'.domains.edu_agent.data_model', ROOT/'source/runtime/tau2/domains/edu_agent/data_model.py')
    canvas = _load(NAMESPACE+'.domains.canvas_tutoring.tools', ROOT/'source/runtime/tau2/domains/canvas_tutoring/tools.py')
    analytics = _load(NAMESPACE+'.domains.edu_agent.tools.analytics_tools', ROOT/'source/runtime/tau2/domains/edu_agent/tools/analytics_tools.py')
    process = _load('sarj_teacharena_process', ROOT/'source/evaluator/evaluator_process.py',predicates=True)
    goal = _load('sarj_teacharena_goal', ROOT/'source/evaluator/evaluator_goal_state.py')
    return db.EduAgentDB, canvas.CanvasTools, analytics.AnalyticsTools, process.ProcessRewardEvaluator, goal.GoalStateEvaluator


def toolkits(state):
    db_type, canvas, analytics, _, _ = modules()
    db = db_type.model_validate(state)
    kits = [canvas(db), analytics(db)]
    methods = {name: getattr(kit, name) for kit in kits for name in dir(kit)
               if callable(getattr(kit, name, None)) and getattr(getattr(kit, name), '__tool__', False)}
    return db, kits, methods


def assertion(kits, spec):
    for kit in kits:
        if hasattr(kit, spec['func_name']):
            return bool(getattr(kit, spec['func_name'])(**spec['arguments'])) == spec['assert_value']
    raise ValueError('Unsupported source assertion: '+spec['func_name'])
