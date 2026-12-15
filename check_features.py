"""Reconstruct every correlation via centered normalized dot products, no corrcoef."""
from pathlib import Path
import csv,hashlib,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
ROOT=Path(__file__).resolve().parent;P=ROOT/'private-data'
m=json.loads((ROOT/'FEATURE_INPUT_MANIFEST.json').read_text());assert hashlib.sha256((P/'features.npz').read_bytes()).hexdigest()==m['features_sha256']
link=json.loads((P/'feature-row-linkage.json').read_text());assert hashlib.sha256((P/'feature-row-linkage.json').read_bytes()).hexdigest()==m['private_linkage_sha256']
with (P/'phenotype.csv').open() as f:metadata={r['FILE_ID'].strip():r for r in csv.DictReader(f)}
z=np.load(P/'features.npz',allow_pickle=False);x=z['x'];y=z['y'];largest=0.
assert x.shape==(m['eligible_subjects'],19902)
for index,identifier in enumerate(link['identifiers']):
 a=np.loadtxt(P/'rois'/f'{identifier}.1D',comments='#',dtype=np.float64);centered=a-a.mean(axis=0);norm=np.sqrt(np.sum(centered*centered,axis=0));unit=centered/norm
 expected=(unit.T@unit)[np.triu_indices(200,k=1)]
 error=float(np.max(np.abs(expected-x[index,:19900])));largest=max(largest,error);assert error<=2e-12
 row=metadata[identifier];assert x[index,-2]==float(row['AGE_AT_SCAN']) and x[index,-1]==int(row['SEX'])-1 and y[index]==int(row['DX_GROUP'])-1
result={'passed':True,'subjects_checked':len(y),'correlations_checked':19900*len(y),'max_absolute_correlation_difference':largest,'tolerance':2e-12,'metadata_features_and_labels_all_checked':True,'independent_formula':True,'shared_numpy_runtime':True,'classifier_outcomes_scored':False}
out=ROOT/'FEATURE_VALIDATION.json';assert not out.exists(),'Preserve first validation';out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
