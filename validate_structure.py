"""Private complete-cohort structural audit, gated on terminal acquisition."""
from pathlib import Path
import collections,csv,hashlib,json,math
ROOT=Path(__file__).resolve().parent;P=ROOT/'private-data'
summary=json.loads((P/'derivative-acquisition-summary.json').read_text())
assert summary['complete'] and summary['visited']==summary['expected']==1035
manifest=json.loads((P/'acquisition-manifest.json').read_text())
assert hashlib.sha256((P/'phenotype.csv').read_bytes()).hexdigest()==manifest['metadata_sha256']
with (P/'phenotype.csv').open() as f:rows=list(csv.DictReader(f))
linked={r['FILE_ID'].strip():r for r in rows if r['FILE_ID'].strip() in set(manifest['derivative_identifiers'])}
subjects=[r['SUB_ID'] for r in linked.values()]
assert len(subjects)==len(set(subjects)),'Duplicate subjects require prospective cohort resolution'
results=[];canonical=None
for identifier in manifest['derivative_identifiers']:
 row=linked[identifier];receipt=json.loads((P/'receipts'/f'{identifier}.json').read_text());reasons=[]
 if receipt['status']==404:reasons.append('derivative_unavailable')
 else:
  assert receipt['status']==200
  body=(P/'rois'/f'{identifier}.1D').read_bytes();assert hashlib.sha256(body).hexdigest()==receipt['sha256']
  lines=body.decode().splitlines();headers=[x for x in lines if x.strip().startswith('#')]
  header=headers[0].lstrip('#').split() if len(headers)==1 else []
  if len(header)!=200 or len(set(header))!=200:reasons.append('invalid_roi_header')
  data=[]
  try:
   data=[[float(x) for x in line.split()] for line in lines if line.strip() and not line.strip().startswith('#')]
   if len(data)<3:reasons.append('fewer_than_three_timepoints')
   if any(len(r)!=200 for r in data):reasons.append('invalid_row_width')
   elif any(not math.isfinite(x) for r in data for x in r):reasons.append('nonfinite_time_series')
   elif data and any(all(r[j]==data[0][j] for r in data) for j in range(200)):reasons.append('constant_roi')
  except ValueError:reasons.append('nonnumeric_time_series')
  if not reasons:
   if canonical is None:canonical=header
   assert header==canonical,'Header mismatch requires explicit review before features'
 if not row['SITE_ID'].strip():reasons.append('missing_site')
 for field in ['DX_GROUP','SEX']:
  if row[field].strip() not in ['1','2']:reasons.append('invalid_'+field.lower())
 try:
  age=float(row['AGE_AT_SCAN'])
  if not math.isfinite(age) or age<=0:reasons.append('invalid_age')
 except ValueError:reasons.append('invalid_age')
 results.append({'identifier':identifier,'eligible':not reasons,'reasons':reasons})
output=P/'structural-audit.json'
assert not output.exists(),'Preserve first structural audit'
output.write_text(json.dumps(results,indent=2)+'\n')
counts=collections.Counter(reason for r in results for reason in r['reasons'])
aggregate={'visited':len(results),'eligible':sum(r['eligible'] for r in results),'exclusion_reasons':dict(counts),'outcomes_scored':False,'participant_records_public':False}
(ROOT/'qa/structural-audit-aggregate.json').write_text(json.dumps(aggregate,indent=2)+'\n')
print(json.dumps(aggregate))
