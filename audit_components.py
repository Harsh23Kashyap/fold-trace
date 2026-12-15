"""Source-bound authored control-flow checks; no participant data or model fit."""
from pathlib import Path
from types import SimpleNamespace
import ast,hashlib,json,math,os,pickle,tempfile
import numpy as np
ROOT=Path(__file__).resolve().parent
source=ROOT/'sources/upstream-code/main_classifier.py'
text=source.read_text();tree=ast.parse(text)
intake=json.loads((ROOT/'sources/upstream-intake.json').read_text())
# Bind the run to the clone commit, independently of any manifest schema.
import subprocess
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=source.parent,text=True).strip()
assert head=='7459f29476f45de5277465096eb63d265bd46efe'
assert subprocess.check_output(['git','status','--porcelain'],cwd=source.parent,text=True)==''
functions={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
code_hashes={}
def extract(name,namespace):
 node=functions[name];segment=ast.get_source_segment(text,node);code_hashes[name]=hashlib.sha256(segment.encode()).hexdigest()
 exec(compile(ast.Module(body=[node],type_ignores=[]),str(source)+':'+name,'exec'),namespace)
 return namespace[name]
fits=[]
class IdentityScaler:
 def fit_transform(self,x):return x
 def transform(self,x):return x
class InstrumentedEstimator:
 def __init__(self,**kwargs):self.coef_=np.zeros((1,2))
 def fit(self,x,y):fits.append(len(x));return self
 def predict(self,x):return (x[:,0].astype(int)%2)
def accuracy(predicted,observed):return float(np.mean(predicted==np.asarray(observed).ravel()))
namespace={'np':np,'os':os,'pickle':pickle,'StandardScaler':IdentityScaler,'LogisticRegression':InstrumentedEstimator,'accuracy_score':accuracy}
cv=extract('cross_validation',namespace)
x=np.stack([np.arange(20),np.ones(20)],axis=1);y=(np.arange(20)%2).reshape(-1,1)
validation=[np.arange(i*4,(i+1)*4) for i in range(5)]
training=[np.setdiff1d(np.arange(20),v) for v in validation]
with tempfile.TemporaryDirectory() as directory:
 output=cv(x,y,[training,validation],[np.zeros((1,2))],[None],use_model='lr',dist_p=directory)
fold_result={'requested_folds':5,'expected_fits':5,'observed_instrumented_fits':len(fits),'returned_fold_records':len(output[0]),'expected_held_out_rows':20,'returned_held_out_rows':len(output[4][2]),'complete_fold_contract_passed':len(fits)==5 and len(output[4][2])==20,'real_classifier_training':False}
delong=extract('DeLong',{'np':np,'compare_auc_delong_xu':SimpleNamespace(delong_roc_test=lambda *args:np.asarray([[-2.0]]))})
value=delong(np.asarray([0,1]),np.asarray([1,0]),np.asarray([0,1]))
delong_result={'instrumented_helper_log10_p':-2.0,'contract_p':0.01,'observed_wrapper_p':value,'base_ten_inverse_contract_passed':math.isclose(value,0.01,rel_tol=1e-12),'statistical_test_validity_evaluated':False}
try:range('100');cli={'string_range_accepted':True}
except TypeError:cli={'string_range_accepted':False,'observed_exception':'TypeError'}
result={'source_commit':head,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'extracted_functions_sha256':code_hashes,'fixture_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'fold_coverage':fold_result,'p_value_transform':delong_result,'cli_string_boundary':cli,'participant_data_used':False,'paper_results_reproduced':False,'paper_invalidity_established':False}
out=ROOT/'qa/component-audit-first.json';assert not out.exists(),'Preserve first result'
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
