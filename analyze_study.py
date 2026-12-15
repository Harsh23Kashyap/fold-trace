"""Predeclared aggregate accounting analysis, with descriptive tests clearly separated."""
from pathlib import Path
import hashlib,json,math,sys
import numpy as np
from scipy.stats import t as student_t
ROOT=Path(__file__).resolve().parent;name=sys.argv[1]
assert name in ['first-run','fresh-repeat']
source=ROOT/'results'/name/'aggregate-folds.json';data=json.loads(source.read_text());assert data['complete'] and data['all_models_converged']
rows=data['fold_records'];assert len(rows)==141

def describe(selected,direction):
 n=sum(r['test_rows'] for r in selected);p=sum(r['positive_correct'][direction] for r in selected);q=sum(r['negative_correct'][direction] for r in selected)
 differences=np.asarray([(r['positive_correct'][direction]-r['negative_correct'][direction])/r['test_rows'] for r in selected])
 tests={'meaning':'Descriptive fold-sensitivity calculations, not calibrated population inference','fold_count':len(selected),'uncorrected_p':None,'corrected_p':None}
 if len(selected)>1:
  mean=float(differences.mean());variance=float(differences.var(ddof=1))
  if variance==0:uncorrected=corrected=1. if mean==0 else 0.
  else:
   uncorrected=float(2*student_t.sf(abs(mean)/math.sqrt(variance/len(selected)),len(selected)-1))
   corrected=float(2*student_t.sf(abs(mean)/math.sqrt(variance*(1/len(selected)+1/(selected[0]['k']-1))),len(selected)-1))
  tests.update(uncorrected_p=uncorrected,corrected_p=corrected)
 return {'held_out_instances':n,'positive_correct':p,'negative_correct':q,'positive_accuracy':p/n,'negative_accuracy':q/n,'paired_accuracy_contrast_pp':100*(p-q)/n,'base_accuracy':sum(r['base_correct'] for r in selected)/n,'positive_only_correct':sum(r['positive_only_correct'][direction] for r in selected),'negative_only_correct':sum(r['negative_only_correct'][direction] for r in selected),'descriptive_fold_tests':tests}
settings=[];primary=[]
for k in [2,5,10]:
 for repeats in [1,2,4]:
  for arm in ['first_fold_global','complete_global','complete_training']:
   selected=[r for r in rows if r['k']==k and r['repeat']<repeats and r['arm']==('training_complete' if arm=='complete_training' else 'global_complete') and (arm!='first_fold_global' or r['fold']==0)]
   assert len(selected)==repeats*(1 if arm=='first_fold_global' else k)
   for direction in range(8):settings.append({'k':k,'repeats':repeats,'arm':arm,'direction':direction,**describe(selected,direction)})
 for direction in range(8):
  a=next(s for s in settings if s['k']==k and s['repeats']==4 and s['arm']=='first_fold_global' and s['direction']==direction)
  b=next(s for s in settings if s['k']==k and s['repeats']==4 and s['arm']=='complete_global' and s['direction']==direction)
  primary.append({'k':k,'direction':direction,'first_fold_instances':a['held_out_instances'],'complete_instances':b['held_out_instances'],'coverage_fraction':a['held_out_instances']/b['held_out_instances'],'first_minus_complete_contrast_pp':a['paired_accuracy_contrast_pp']-b['paired_accuracy_contrast_pp'],'first_contrast_pp':a['paired_accuracy_contrast_pp'],'complete_contrast_pp':b['paired_accuracy_contrast_pp']})
references=[]
for fold in range(5):
 keys=[f'{arm}-k5-r0-f{fold}' for arm in ['training_complete','training_full_svd_reference']]
 z=[np.load(ROOT/'private-data'/name/(key+'-predictions.npz'),allow_pickle=False) for key in keys]
 assert np.array_equal(z[0]['test'],z[1]['test'])
 references.append({'fold':fold,'held_out_rows':len(z[0]['test']),'base_prediction_disagreements':int(np.sum(z[0]['base']!=z[1]['base'])),'positive_prediction_disagreements':np.sum(z[0]['positive']!=z[1]['positive'],axis=0).tolist(),'negative_prediction_disagreements':np.sum(z[0]['negative']!=z[1]['negative'],axis=0).tolist(),'comparison_scope':'Randomized versus exact-full-SVD preprocessing; perturbations expressed in each fitted PCA basis'})
summary={'complete':True,'settings':settings,'primary_max_repeat_contrasts':primary,'full_svd_reference':references,'source_aggregate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'scope':'989-subject eligible finite public cohort if input manifest confirms; repeated held-out instances and nested settings are dependent. No clinical, population-null or universal-method claim.','inference':'Complete tabulation/ranges; descriptive t summaries only. No confidence interval or false-positive-rate claim.'}
out=ROOT/'results'/name/'analysis.json';assert not out.exists(),'Preserve first analysis';out.write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
print(json.dumps({'settings':len(settings),'primary_contrasts':len(primary),'reference_folds':len(references),'complete':True}))
