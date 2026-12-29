"""Verify the pinned private sibling checkouts without updating them."""
import hashlib,json,pathlib,subprocess
here=pathlib.Path(__file__).resolve().parent
papers=json.loads((here/'series.json').read_text())
assert [x['paper'] for x in papers]==['I','II','III','IV','V','VI']
for x in papers:
 d=here.parent/x['directory']
 def git(*args):return subprocess.check_output(['git','-C',d,*args],text=True).strip()
 assert (d/'.git').exists() and (d/x['entry']).is_file()
 assert git('rev-parse','HEAD')==x['revision'],d
 assert not git('status','--porcelain'),d
 assert not git('remote'),d
 tracked=set(git('ls-files').splitlines())
 assert x['entry'] in tracked
 if x['paper']!='I':
  for line in (d/'archive.sha256').read_text().splitlines():
   digest,file=line.split('  ',1)
   assert file in tracked and hashlib.sha256((d/file).read_bytes()).hexdigest()==digest,file
 print(x['paper'],x['revision'][:12],x['title'],flush=True)
 if x['paper']=='VI':
  receipt=subprocess.check_output(['python3','audit/replicate.py'],cwd=d)
  assert receipt==(d/'audit/receipt.txt').read_bytes()
  print(receipt.decode())
