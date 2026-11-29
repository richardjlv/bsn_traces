"""Reconta os XML preservados sem somar executores aos casos internos."""
import json
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
BDD = {'sensor_test', 'test_BSN_P03', 'test_check_bsn', 'test_data_persistance',
       'test_health_status', 'test_injector', 'test_knowledge_repo',
       'test_managing_system', 'test_managing_system_bdd17', 'test_managing_system_bdd18'}


def counts(files):
    result = Counter()
    for path in files:
        for case in ET.parse(path).getroot().iter('testcase'):
            skipped = case.find('skipped')
            status = ('FAIL' if case.find('failure') is not None else
                      'ERROR' if case.find('error') is not None else
                      ('XFAIL' if skipped.get('type') == 'pytest.xfail' else 'SKIP')
                      if skipped is not None else 'PASS')
            result[status] += 1
    return dict(result, total=sum(result.values()))


report = {'ros1': {}, 'ros2': {}}
for run in sorted((ROOT / 'ros1_consecutiva').glob('rodada_*')):
    files = sorted((run / 'xml').rglob('*.xml'))
    internal = [p for p in files if not p.name.startswith('rostest-')]
    bdd = [p for p in internal if p.stem.removeprefix('rosunit-') in BDD]
    packages = [p for p in internal if p not in bdd]
    report['ros1'][run.name] = {
        'pacotes': counts(packages), 'bdd': counts(bdd), 'internos': counts(internal),
        'executores': counts(p for p in files if p not in internal),
        'soma_atributos_tests': sum(int(e.get('tests', 0)) for p in files
                                   for e in ET.parse(p).getroot().iter()
                                   if e.tag in ('testsuite', 'testsuites')),
    }
report['ros1_paciente_complementar'] = counts((ROOT / 'ros1_paciente/xml').rglob('rosunit-*.xml'))
r2 = ROOT / 'ros2_completa'
packages = sorted((r2 / 'packages_junit').glob('*.xml'))
bdd = sorted((r2 / 'internal_junit').glob('*.xml'))
report['ros2'] = {'pacotes': counts(packages), 'bdd': counts(bdd), 'internos': counts(packages + bdd)}
report['cobertura_ros2'] = {}
for phase in ('packages', 'bdd', 'combined'):
    totals = json.loads((r2 / 'relatorios' / phase / 'coverage_production.json').read_text())['totals']
    report['cobertura_ros2'][phase] = totals
print(json.dumps(report, ensure_ascii=False, indent=2))
