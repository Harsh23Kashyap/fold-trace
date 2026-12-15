"""Acquire every published derivative; keep participant receipts private."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json,urllib.request,urllib.error,time,os
ROOT=Path(__file__).resolve().parent
PRIVATE=ROOT/'private-data'
manifest=json.loads((PRIVATE/'acquisition-manifest.json').read_text())
assert hashlib.sha256((PRIVATE/'phenotype.csv').read_bytes()).hexdigest()==manifest['metadata_sha256']
bodies=PRIVATE/'rois';bodies.mkdir(exist_ok=True)
receipts=PRIVATE/'receipts';receipts.mkdir(exist_ok=True)
def fetch(identifier):
 path=bodies/(identifier+'.1D');receipt=receipts/(identifier+'.json')
 if receipt.exists():
  old=json.loads(receipt.read_text())
  if old['status']==200:
   assert path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==old['sha256']
   return old
  if old['status']==404:return old
 elif path.exists():
  raise RuntimeError('Unreceipted body requires explicit recovery')
 url='https://s3.amazonaws.com/fcp-indi/data/Projects/ABIDE_Initiative/Outputs/cpac/nofilt_noglobal/rois_cc200/'+identifier+'_rois_cc200.1D'
 attempts=[];result=None
 for attempt in range(3):
  try:
   with urllib.request.urlopen(url,timeout=60) as response:
    body=response.read();status=response.status
   assert status==200 and body
   temp=path.with_suffix('.part');temp.write_bytes(body);os.replace(temp,path)
   result={'identifier':identifier,'status':200,'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'attempts':attempts+[{'status':200}]};break
  except urllib.error.HTTPError as error:
   attempts.append({'status':error.code})
   if error.code==404:
    result={'identifier':identifier,'status':404,'attempts':attempts};break
  except Exception as error:
   attempts.append({'transport_error':type(error).__name__})
  if attempt<2:time.sleep(attempt+1)
 if result is None:result={'identifier':identifier,'status':'unresolved','attempts':attempts}
 temp=receipt.with_suffix('.part');temp.write_text(json.dumps(result,indent=2)+'\n');os.replace(temp,receipt)
 return result
counts={'downloaded':0,'unavailable':0,'unresolved':0};total_bytes=0
with ThreadPoolExecutor(max_workers=4) as pool:
 for number,result in enumerate(pool.map(fetch,manifest['derivative_identifiers']),1):
  counts['downloaded' if result['status']==200 else 'unavailable' if result['status']==404 else 'unresolved']+=1
  total_bytes+=result.get('bytes',0)
  if number%25==0:print(json.dumps({'visited':number,'total':len(manifest['derivative_identifiers']),**counts,'bytes':total_bytes}),flush=True)
summary={'visited':sum(counts.values()),'expected':len(manifest['derivative_identifiers']),**counts,'bytes':total_bytes,'complete':counts['unresolved']==0,'scored_outcomes':False}
(PRIVATE/'derivative-acquisition-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary),flush=True)
if not summary['complete']:raise SystemExit(2)
