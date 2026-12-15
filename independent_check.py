"""Reconstruct every held-out prediction and denominator from private numeric provenance."""
from pathlib import Path
import hashlib,json,os,sys
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS']:os.environ[key]='1'
import numpy as np
ROOT=Path(__file__).resolve().parent;name=sys.argv[1];P=ROOT/'private-data';out=P/name
manifest=json.loads((out/'output-manifest.json').read_text())
for file,sha in manifest.items():assert hashlib.sha256((out/file).read_bytes()).hexdigest()==sha
freeze=json.loads((ROOT/'STUDY_INPUT_FREEZE.json').read_text());z=np.load(P/'features.npz',allow_pickle=False);x,y=z['x'],z['y'];directions=np.load(P/'frozen-study-inputs/directions.npz',allow_pickle=False)['directions']
rows=json.loads((ROOT/'results'/name/'aggregate-folds.json').read_text());assert rows['complete'] and len(rows['fold_records'])==141

def transform(parameters):
 # Direct formula, independently orchestrated rather than sklearn transforms.
 a=(x-parameters['pre_mean'])/parameters['pre_scale']
 return (a-parameters['pca_mean'])@parameters['components'].T

global_projected=transform(np.load(out/'global-preprocessor.npz',allow_pickle=False))
seen={};total=0;max_score_delta=0.
for index,r in enumerate(rows['fold_records']):
 split=np.load(P/'frozen-study-inputs'/f"k{r['k']}-r{r['repeat']}-f{r['fold']}.npz",allow_pickle=False);train,test=split['train'],split['test']
 assert len(set(train.tolist())&set(test.tolist()))==0 and set(train.tolist())|set(test.tolist())==set(range(len(y)))
 assert len(test)==r['test_rows'] and len(train)==r['training_rows']
 key=(r['arm'],r['k'],r['repeat']);seen.setdefault(key,np.zeros(len(y),dtype=int));seen[key][test]+=1
 saved=np.load(out/(r['key']+'-predictions.npz'),allow_pickle=False);params=np.load(out/(r['key']+'-parameters.npz'),allow_pickle=False)
 assert np.array_equal(test,saved['test'])
 projected=global_projected if r['arm']=='global_complete' else transform(params)
 t=(projected[test]-params['post_mean'])/params['post_scale']
 base=t@params['coef'].ravel()+params['intercept'][0];delta=float(np.max(np.abs(base-saved['base_score'])));max_score_delta=max(max_score_delta,delta);assert delta<5e-9
 perturb=t@directions.T
 positive=(base[:,None]+perturb>0).astype(np.int8);negative=(base[:,None]-perturb>0).astype(np.int8)
 assert np.array_equal(base>0,saved['base']) and np.array_equal(positive,saved['positive']) and np.array_equal(negative,saved['negative'])
 cp=positive==y[test,None];cn=negative==y[test,None]
 for field,values in [('positive_correct',cp.sum(0)),('negative_correct',cn.sum(0)),('positive_only_correct',(cp&~cn).sum(0)),('negative_only_correct',(cn&~cp).sum(0))]:assert r[field]==values.tolist()
 assert r['base_correct']==int(np.sum((base>0)==y[test]))
 total+=len(test)*17
 if (index+1)%10==0:print(json.dumps({'arm_folds_checked':index+1,'total':141}),flush=True)
for key,counts in seen.items():assert np.all(counts==1),key
result={'passed':True,'arm_folds_checked':len(rows['fold_records']),'complete_partition_groups':len(seen),'held_out_classifications_reconstructed':total,'max_absolute_base_score_difference':max_score_delta,'score_tolerance':5e-9,'all_prediction_arrays_and_integer_aggregates_match':True,'train_test_disjoint_and_complete_coverage':True,'scope':'Independent direct preprocessing/linear-score/count reconstruction; shared NumPy and fitted numerical parameters. Not independent model training or population inference.'}
path=ROOT/'results'/name/'independent-validation.json';assert not path.exists();path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
