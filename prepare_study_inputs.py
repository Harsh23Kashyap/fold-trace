"""Freeze deterministic complete-cohort folds and perturbations before fitting."""
from pathlib import Path
import hashlib,json,os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['VECLIB_MAXIMUM_THREADS']='1'
import numpy as np
from sklearn.model_selection import StratifiedKFold
ROOT=Path(__file__).resolve().parent;P=ROOT/'private-data'
m=json.loads((ROOT/'FEATURE_INPUT_MANIFEST.json').read_text());assert json.loads((ROOT/'FEATURE_VALIDATION.json').read_text())['passed']
assert hashlib.sha256((P/'features.npz').read_bytes()).hexdigest()==m['features_sha256']
z=np.load(P/'features.npz',allow_pickle=False);x,y=z['x'],z['y']
out=P/'frozen-study-inputs';assert not out.exists(),'Preserve first input freeze';out.mkdir()
files={};specifications=[]
def save(name,**arrays):
 path=out/name;np.savez(path,**arrays);files[name]=hashlib.sha256(path.read_bytes()).hexdigest()
for k in [2,5,10]:
 for repeat in range(4):
  splitter=StratifiedKFold(n_splits=k,shuffle=True,random_state=2026121500+100*k+repeat)
  seen=np.zeros(len(y),dtype=int)
  for fold,(train,test) in enumerate(splitter.split(x,y)):
   assert not np.intersect1d(train,test).size and len(train)>256
   assert len(np.unique(y[train]))==2
   seen[test]+=1
   name=f'k{k}-r{repeat}-f{fold}.npz';save(name,train=train,test=test)
   specifications.append({'k':k,'repeat':repeat,'fold':fold,'file':name,'training_rows':len(train),'test_rows':len(test)})
  assert np.all(seen==1)
rng=np.random.default_rng(2026121519);save('directions.npz',directions=rng.standard_normal((8,256))/5.)
freeze={'features_sha256':m['features_sha256'],'subject_count':len(y),'feature_count':x.shape[1],'folds':specifications,'private_input_hashes':files,'directions':8,'outcomes_scored':False,'seed_rule':'2026121500+100*K+repeat; perturbations2026121519','split_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'STUDY_INPUT_FREEZE.json').write_text(json.dumps(freeze,indent=2)+'\n');print(json.dumps({'subjects':len(y),'folds':len(specifications),'directions':8,'all_repeats_complete_coverage':True,'outcomes_scored':False}))
