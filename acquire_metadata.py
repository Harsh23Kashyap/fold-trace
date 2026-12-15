"""Acquire the published public PCP metadata without exposing participant records."""
from pathlib import Path
import csv,hashlib,io,json,re,urllib.request
ROOT=Path(__file__).resolve().parent
out=ROOT/'private-data';out.mkdir(exist_ok=True)
url='https://s3.amazonaws.com/fcp-indi/data/Projects/ABIDE_Initiative/Phenotypic_V1_0b_preprocessed1.csv'
path=out/'phenotype.csv'
if path.exists():raise SystemExit('Metadata exists; verify its receipt instead of replacing it')
with urllib.request.urlopen(url,timeout=45) as response:body=response.read()
path.write_bytes(body)
reader=csv.DictReader(io.StringIO(body.decode('utf-8-sig')));rows=list(reader)
assert {'FILE_ID','SITE_ID','AGE_AT_SCAN','SEX','DX_GROUP'}.issubset(reader.fieldnames)
ids=[];excluded=[]
for row in rows:
 file_id=row['FILE_ID'].strip()
 if not file_id or file_id=='no_filename':excluded.append('no published derivative identifier');continue
 assert re.fullmatch(r'[A-Za-z0-9_]+',file_id)
 ids.append(file_id)
assert len(ids)==len(set(ids)),'Duplicate derivative identifiers require resolution'
manifest={'source':url,'metadata_sha256':hashlib.sha256(body).hexdigest(),'metadata_bytes':len(body),'metadata_rows':len(rows),'derivative_identifiers':ids,'no_derivative_id_rows':len(excluded),'pipeline':'cpac','strategy':'nofilt_noglobal','derivative':'rois_cc200','scored_outcomes':False}
(out/'acquisition-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({k:manifest[k] for k in ['metadata_rows','metadata_bytes','metadata_sha256','no_derivative_id_rows','scored_outcomes']}|{'derivative_count':len(ids)}))
