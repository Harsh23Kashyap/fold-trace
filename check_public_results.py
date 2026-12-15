"""Reconstruct every public aggregate contrast and descriptive test from fold counts."""
from pathlib import Path
import json,math
import numpy as np
from scipy.stats import t as student_t
R=Path(__file__).resolve().parent
first=R/'results/first-run';repeat=R/'results/fresh-repeat'
for name in ['aggregate-folds.json','analysis.json','independent-validation.json']:assert (first/name).read_bytes()==(repeat/name).read_bytes(),name
folds=json.loads((first/'aggregate-folds.json').read_text());analysis=json.loads((first/'analysis.json').read_text())
assert folds['complete'] and folds['all_models_converged'] and len(folds['fold_records'])==141
assert len(analysis['settings'])==216 and len(analysis['primary_max_repeat_contrasts'])==24
for s in analysis['settings']:
 arm='training_complete' if s['arm']=='complete_training' else 'global_complete'
 rows=[r for r in folds['fold_records'] if r['arm']==arm and r['k']==s['k'] and r['repeat']<s['repeats'] and (s['arm']!='first_fold_global' or r['fold']==0)]
 d=s['direction'];n=sum(r['test_rows'] for r in rows)
 for key in ['positive_correct','negative_correct','positive_only_correct','negative_only_correct']:assert s[key]==sum(r[key][d] for r in rows)
 assert s['held_out_instances']==n and abs(s['paired_accuracy_contrast_pp']-100*(s['positive_correct']-s['negative_correct'])/n)<1e-12
 assert s['positive_correct']-s['negative_correct']==s['positive_only_correct']-s['negative_only_correct']
 assert abs(s['base_accuracy']-sum(r['base_correct'] for r in rows)/n)<1e-12
 differences=np.array([(r['positive_correct'][d]-r['negative_correct'][d])/r['test_rows'] for r in rows]);tests=s['descriptive_fold_tests'];assert tests['fold_count']==len(rows)
 if len(rows)==1:assert tests['uncorrected_p'] is None and tests['corrected_p'] is None
 else:
  mean=float(differences.mean());variance=float(differences.var(ddof=1))
  for key,factor in [('uncorrected_p',1/len(rows)),('corrected_p',1/len(rows)+1/(s['k']-1))]:
   expected=(1. if mean==0 else 0.) if variance==0 else float(2*student_t.sf(abs(mean)/math.sqrt(variance*factor),len(rows)-1))
   assert math.isclose(tests[key],expected,rel_tol=1e-12,abs_tol=1e-14)
for p in analysis['primary_max_repeat_contrasts']:
 values=[s for s in analysis['settings'] if s['k']==p['k'] and s['repeats']==4 and s['direction']==p['direction']]
 a=next(s for s in values if s['arm']=='first_fold_global');b=next(s for s in values if s['arm']=='complete_global')
 assert p['first_fold_instances']==a['held_out_instances'] and p['complete_instances']==b['held_out_instances']==3956
 assert abs(p['first_minus_complete_contrast_pp']-(a['paired_accuracy_contrast_pp']-b['paired_accuracy_contrast_pp']))<1e-12
print(json.dumps({'passed':True,'arm_setting_direction_summaries':216,'primary_contrasts':24,'complete_reports_byte_equal':3,'scope':'All public arithmetic/test summaries reconstructed from complete saved fold counts; no participant inputs or model training in this check.'}))
