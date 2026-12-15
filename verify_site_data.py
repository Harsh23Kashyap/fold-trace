"""Check the complete public projection, not a sample of chart values."""
from pathlib import Path
import hashlib,json,re
R=Path(__file__).resolve().parent;site=R/'site'
s=json.loads((site/'study.json').read_text());analysis=json.loads((R/'results/first-run/analysis.json').read_text());folds=json.loads((R/'results/first-run/aggregate-folds.json').read_text())
assert s['analysis']==analysis and s['folds']==folds['fold_records']
for key,path in [('inputs','FEATURE_INPUT_MANIFEST.json'),('validation','results/first-run/independent-validation.json'),('reproduction','REPRODUCTION.json')]:assert s[key]==json.loads((R/path).read_text())
assert s['protocol_sha256']==hashlib.sha256((R/'PROTOCOL.json').read_bytes()).hexdigest()
assert s['source_sha256']==hashlib.sha256((R/'results/first-run/aggregate-folds.json').read_bytes()).hexdigest()
sha=hashlib.sha256((site/'study.json').read_bytes()).hexdigest();assert sha==(site/'data-hash.txt').read_text().strip()
assert f'content="{sha}"' in (site/'index.html').read_text()
assert not re.search(r'(?:Pitt|NYU|KKI|UM|UCLA)_\d{5,}',(site/'study.json').read_text())
print(json.dumps({'passed':True,'complete_summaries':len(s['analysis']['settings']),'complete_fitted_arm_fold_records':len(s['folds']),'source_bound':True,'study_sha256':sha,'participant_arrays_in_projection':False}))
