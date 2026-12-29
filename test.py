from pathlib import Path
import subprocess,sys,shutil,tempfile
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'dataset';shutil.copytree('dataset',p)
 def run(code,match):
  t=subprocess.run([sys.executable,'.chainguard/audit.py',str(p)],capture_output=True,text=True)
  assert (t.returncode==code and match in t.stdout), t
  print(t.stdout.strip())
 run(0,'passed')
 f=p/'eval.csv';good=f.read_text()
 f.write_text(good.replace('Please replace the shirt','Ｗhere is   my REFUND?'))
 run(1,'cross-split overlap with conflicting label')
 f.write_text(good.rsplit('hindi',1)[0]);run(1,'cohort hindi')
 f.write_text(good+good.splitlines()[1]+'\n');run(1,'duplicate prompt')
 f.write_text('bad,header\n');run(2,'Cannot audit')
 f.write_text(good);run(0,'passed')

 # Copies of training prompts do not count toward a cohort quota.
 f.write_text(good.replace('Please replace the shirt','Where is my refund?'))
 run(1,'cohort retail has 0 cases')
 f.write_text(good)
 contract=p/'contract.json';contract.write_text('{"retail":true}');run(2,'Cannot audit')
 contract.write_text('{"retail":1,"hindi":1}')
 f.write_text(good+'hindi,   ,missing\\n');run(1,'malformed')
 f.write_text(good);run(0,'passed')
