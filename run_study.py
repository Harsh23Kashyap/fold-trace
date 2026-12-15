"""Complete fixed ABIDE component study; row-level predictions/provenance stay private."""
from pathlib import Path
import hashlib,json,os,sys,time,warnings
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS']:os.environ[key]='1'
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.exceptions import ConvergenceWarning
ROOT=Path(__file__).resolve().parent;P=ROOT/'private-data';start=time.monotonic()
name=sys.argv[1]
assert name in ['first-run','fresh-repeat']
protocol=json.loads((ROOT/'PROTOCOL.json').read_text());freeze=json.loads((ROOT/'STUDY_INPUT_FREEZE.json').read_text())
assert hashlib.sha256((P/'features.npz').read_bytes()).hexdigest()==freeze['features_sha256']
for file,sha in freeze['private_input_hashes'].items():assert hashlib.sha256((P/'frozen-study-inputs'/file).read_bytes()).hexdigest()==sha
for file,sha in protocol['code_hashes'].items():assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==sha,(file,'changed after freeze')
out=P/name;assert not out.exists(),'First attempt must be preserved, not overwritten';out.mkdir()
z=np.load(P/'features.npz',allow_pickle=False);x,y=z['x'],z['y'];directions=np.load(P/'frozen-study-inputs/directions.npz',allow_pickle=False)['directions']
assert x.shape[1]==19902 and len(y)==freeze['subject_count']
records=[];global_pre=None

def preprocess(fit_x,all_x,solver,seed):
 scaler=StandardScaler();a=scaler.fit_transform(fit_x);b=scaler.transform(all_x)
 assert np.isfinite(a).all() and np.all(scaler.var_>0)
 pca=PCA(n_components=256,svd_solver=solver,random_state=seed,n_oversamples=32,iterated_power=7,power_iteration_normalizer='QR')
 pca.fit(a);assert pca.singular_values_[-1]>np.finfo(float).eps*max(a.shape)*pca.singular_values_[0]
 transformed=pca.transform(b)
 return transformed,{'pre_mean':scaler.mean_,'pre_scale':scaler.scale_,'pca_mean':pca.mean_,'components':pca.components_,'singular_values':pca.singular_values_}

global_x,global_params=preprocess(x,x,'randomized',2026121520)
np.savez(out/'global-preprocessor.npz',**global_params)
for number,spec in enumerate(freeze['folds'],1):
 split=np.load(P/'frozen-study-inputs'/spec['file'],allow_pickle=False);train,test=split['train'],split['test']
 arms=['global_complete','training_complete']
 if spec['k']==5 and spec['repeat']==0:arms.append('training_full_svd_reference')
 for arm in arms:
  key=f"{arm}-k{spec['k']}-r{spec['repeat']}-f{spec['fold']}"
  if arm=='global_complete':projected=global_x;parameters={}
  else:
   solver='full' if arm.endswith('reference') else 'randomized'
   projected,parameters=preprocess(x[train],x,solver,2026121520+1000*spec['k']+100*spec['repeat']+spec['fold'])
  post=StandardScaler();train_z=post.fit_transform(projected[train]);test_z=post.transform(projected[test])
  model=LogisticRegression(C=1.,solver='lbfgs',max_iter=1000)
  with warnings.catch_warnings(record=True) as caught:
   warnings.simplefilter('always');model.fit(train_z,y[train])
  warning_rows=[{'category':w.category.__name__,'message':str(w.message)} for w in caught]
  converged=not any(issubclass(w.category,ConvergenceWarning) for w in caught)
  base_score=test_z@model.coef_[0]+model.intercept_[0]
  perturb=test_z@directions.T
  positive=(base_score[:,None]+perturb>0).astype(np.int8);negative=(base_score[:,None]-perturb>0).astype(np.int8)
  base=(base_score>0).astype(np.int8)
  # Participant-level material is private; public results contain only complete-fold aggregates.
  np.savez(out/(key+'-predictions.npz'),test=test,positive=positive,negative=negative,base=base,base_score=base_score)
  np.savez(out/(key+'-parameters.npz'),**parameters,post_mean=post.mean_,post_scale=post.scale_,coef=model.coef_,intercept=model.intercept_)
  correct_p=positive==y[test,None];correct_n=negative==y[test,None]
  record={**{k:spec[k] for k in ['k','repeat','fold','training_rows','test_rows']},'arm':arm,'key':key,'converged':converged,'iterations':int(model.n_iter_[0]),'warnings':warning_rows,'base_correct':int(np.sum(base==y[test])),'positive_correct':correct_p.sum(axis=0).tolist(),'negative_correct':correct_n.sum(axis=0).tolist(),'positive_only_correct':(correct_p&~correct_n).sum(axis=0).tolist(),'negative_only_correct':(correct_n&~correct_p).sum(axis=0).tolist()}
  records.append(record)
  (out/'progress.json').write_text(json.dumps({'completed_arm_folds':len(records),'last_key':key,'elapsed_seconds':time.monotonic()-start,'complete':False})+'\n')
  print(json.dumps({'completed_arm_folds':len(records),'partition':number,'partitions':len(freeze['folds']),'arm':arm,'elapsed_seconds':time.monotonic()-start}),flush=True)
  if not converged:
   (out/'first-incomplete-fit.json').write_text(json.dumps(record,indent=2)+'\n')
   raise RuntimeError('Convergence failure retained; no tuning or automatic rerun')
result={'fold_records':records,'complete':True,'participant_data_public':False,'all_models_converged':all(r['converged'] for r in records),'feature_sha256':freeze['features_sha256'],'protocol_sha256':hashlib.sha256((ROOT/'PROTOCOL.json').read_bytes()).hexdigest()}
public=ROOT/'results'/name;public.mkdir(parents=True,exist_ok=False)
(public/'aggregate-folds.json').write_text(json.dumps(result,indent=2)+'\n')
files={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob('*.npz')}
(out/'output-manifest.json').write_text(json.dumps(files,indent=2)+'\n')
(out/'progress.json').write_text(json.dumps({'complete':True,'completed_arm_folds':len(records),'elapsed_seconds':time.monotonic()-start})+'\n')
print(json.dumps({'complete':True,'arm_folds':len(records),'elapsed_seconds':time.monotonic()-start}),flush=True)
