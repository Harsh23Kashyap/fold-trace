"""Project checked complete aggregate evidence; never include participant linkage."""
from pathlib import Path
import hashlib,json
r=Path(__file__).resolve().parent
repeat=json.loads((r/'REPRODUCTION.json').read_text());assert repeat['passed']
analysis=json.loads((r/'results/first-run/analysis.json').read_text());folds=json.loads((r/'results/first-run/aggregate-folds.json').read_text());validation=json.loads((r/'results/first-run/independent-validation.json').read_text());assert validation['passed']
assert len(analysis['settings'])==216 and len(folds['fold_records'])==141
payload={'version':1,'analysis':analysis,'folds':folds['fold_records'],'validation':validation,'inputs':json.loads((r/'FEATURE_INPUT_MANIFEST.json').read_text()),'reproduction':repeat,'protocol_sha256':hashlib.sha256((r/'PROTOCOL.json').read_bytes()).hexdigest(),'source_sha256':hashlib.sha256((r/'results/first-run/aggregate-folds.json').read_bytes()).hexdigest(),'cohort':{'published_derivatives':1035,'eligible_subjects':989,'constant_roi_exclusions':46,'paper_reported_subjects':849},'scope':'Complete finite public cohort under frozen rules; no participant identifiers or clinical predictions in this projection.'}
text=json.dumps(payload,separators=(',',':'),allow_nan=False)+'\n';out=r/'site/study.json';out.write_text(text)
sha=hashlib.sha256(out.read_bytes()).hexdigest();(r/'site/data-hash.txt').write_text(sha+'\n');print(len(out.read_bytes()),sha)
