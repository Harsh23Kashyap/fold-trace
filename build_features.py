"""Full eligible public-derivative feature construction; all row-level data private."""
from pathlib import Path
import csv,hashlib,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
ROOT=Path(__file__).resolve().parent;P=ROOT/'private-data'
rows=json.loads((P/'structural-audit.json').read_text());eligible=[r['identifier'] for r in rows if r['eligible']]
assert eligible and not (P/'features.npz').exists(),'Preserve first feature construction'
with (P/'phenotype.csv').open() as f:metadata={r['FILE_ID'].strip():r for r in csv.DictReader(f)}
features=[];labels=[];sites=[];input_hashes={}
for number,identifier in enumerate(eligible,1):
 path=P/'rois'/f'{identifier}.1D';body=path.read_bytes();receipt=json.loads((P/'receipts'/f'{identifier}.json').read_text())
 assert hashlib.sha256(body).hexdigest()==receipt['sha256']
 arr=np.loadtxt(path,comments='#',dtype=np.float64);assert arr.ndim==2 and arr.shape[1]==200
 corr=np.corrcoef(arr,rowvar=False);upper=corr[np.triu_indices(200,k=1)]
 assert len(upper)==19900 and np.isfinite(upper).all()
 row=metadata[identifier]
 features.append(np.concatenate([upper,[float(row['AGE_AT_SCAN']),int(row['SEX'])-1]]))
 labels.append(int(row['DX_GROUP'])-1);sites.append(row['SITE_ID']);input_hashes[identifier]=receipt['sha256']
 if number%100==0:print(json.dumps({'features_constructed':number,'eligible':len(eligible),'classifier_outcomes_scored':False}),flush=True)
x=np.asarray(features,dtype=np.float64);y=np.asarray(labels,dtype=np.int8)
np.savez(P/'features.npz',x=x,y=y)
(P/'feature-row-linkage.json').write_text(json.dumps({'identifiers':eligible,'sites':sites,'input_hashes':input_hashes},indent=2)+'\n')
manifest={'eligible_subjects':len(eligible),'feature_count':x.shape[1],'feature_order':'19900 Pearson strict-upper-triangle correlations in numpy.triu_indices order, AGE_AT_SCAN, SEXminus1','label_mapping':'DX_GROUPminus1; ASD0/control1','features_sha256':hashlib.sha256((P/'features.npz').read_bytes()).hexdigest(),'private_linkage_sha256':hashlib.sha256((P/'feature-row-linkage.json').read_bytes()).hexdigest(),'construction_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'metadata_sha256':hashlib.sha256((P/'phenotype.csv').read_bytes()).hexdigest(),'structural_audit_sha256':hashlib.sha256((P/'structural-audit.json').read_bytes()).hexdigest(),'numpy':np.__version__,'classifier_outcomes_scored':False,'participant_records_public':False}
(ROOT/'FEATURE_INPUT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n');print(json.dumps(manifest),flush=True)
