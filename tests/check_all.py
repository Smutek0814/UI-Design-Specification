"""One command for the local release. Exits at the first failed suite."""
import argparse,os,subprocess,sys,time,json
from pathlib import Path
from datetime import datetime
base=Path(__file__).resolve().parents[1]
arg=argparse.ArgumentParser()
arg.add_argument('--siblings',action='store_true',help='Read sibling sources for the isolated experiment')
args=arg.parse_args()
python=[sys.executable,'-X','utf8']
steps=[['node','tests/theme.cjs','--check'],python+['tests/package_skill.py'],python+['tests/skill_checks.py']]
if args.siblings:steps.append(python+['tests/audit.py'])
steps.extend([python+['tests/lab.py'],python+['tests/verify.py'],['node','tests/render.cjs'],python+['tests/readers.py'],python+['tests/workbench.py']])
report={'started':datetime.now().astimezone().isoformat(timespec='seconds'),'suites':[],'status':'running'}
path=base/'docs/evidence/run.json'
def record():path.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf8')
record()
for cmd in steps:
    label=next(x for x in cmd if x.startswith('tests/'))
    started=time.monotonic()
    print('RUN',label,flush=True)
    result=subprocess.run(cmd,cwd=base,env={**os.environ,'PYTHONOPTIMIZE':''},capture_output=True,encoding='utf8',errors='replace')
    report['suites'].append({'suite':label,'exit':result.returncode,'seconds':round(time.monotonic()-started,2),'checks':[v for v in result.stdout.splitlines() if v]})
    if result.returncode:
        report['status']='failed'
        record()
        print(result.stdout,result.stderr)
        raise SystemExit(1)
    print('PASS',label,flush=True)
    record()
report['status']='passed'
report['finished']=datetime.now().astimezone().isoformat(timespec='seconds')
record()
