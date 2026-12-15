import assert from 'node:assert/strict';
import {auditManifest,exampleManifest} from './site/audit.js';
let count=0;
const check=(input,kinds)=>{const r=auditManifest(input);for(const kind of kinds)assert(r.issues.some(x=>x.kind===kind));count++;return r;};
assert(check(exampleManifest(),[]).completeContract);
const first=check(exampleManifest('first'),['missing_folds','missing_test_coverage']);assert.equal(first.repeats[0].missing,80);
check(exampleManifest('overlap'),['train_test_overlap']);check(exampleManifest('global'),['preprocessing_provenance']);
let x=exampleManifest();x.subjects.push(x.subjects[0]);check(x,['duplicate_subjects']);
x=exampleManifest();x.folds.push(structuredClone(x.folds[0]));check(x,['duplicate_fold','repeated_test_coverage']);
x=exampleManifest();x.folds[0].test.push(x.folds[0].test[0]);check(x,['duplicate_rows','repeated_test_coverage']);
x=exampleManifest();x.folds[0].test.push('unlisted');check(x,['unknown_subjects']);
x=exampleManifest();x.folds[0].train.pop();check(x,['incomplete_partition']);
for(const input of [null,{}, {subjects:[],k:5,folds:[]}, {...exampleManifest(),k:1}, {...exampleManifest(),folds:[{repeat:0,fold:9}]}]){assert.throws(()=>auditManifest(input));count++;}
x=exampleManifest();x.subjects[0]='<img src=x onerror=alert(1)>';for(const f of x.folds){f.train=f.train.map(id=>id==='example-001'?x.subjects[0]:id);f.test=f.test.map(id=>id==='example-001'?x.subjects[0]:id);}assert(check(x,[]).completeContract);
console.log(JSON.stringify({passed:true,contractChecks:count,scope:'Authored structural fixtures, separate from ABIDE study and native application QA.'}));
