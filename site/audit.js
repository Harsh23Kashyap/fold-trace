// Complete K-fold export contracts; imported files remain in the browser.
export function auditManifest(input) {
  const issues = [];
  const add = (kind, message) => issues.push({kind, message});
  if (!input || typeof input !== 'object' || Array.isArray(input)) throw new Error('Use a JSON object with subjects, k and folds.');
  if (!Number.isInteger(input.k) || input.k < 2 || input.k > 50) throw new Error('Set k to an integer from 2 to 50.');
  if (!Array.isArray(input.subjects) || !input.subjects.length || input.subjects.length > 10000) throw new Error('List 1–10,000 subject identifiers.');
  const validId = value => typeof value === 'string' && value.length > 0 && value.length <= 128;
  if (!input.subjects.every(validId)) throw new Error('Subject identifiers must be nonempty strings of at most 128 characters.');
  const universe = new Set(input.subjects);
  if (universe.size !== input.subjects.length) add('duplicate_subjects', `${input.subjects.length - universe.size} repeated identifiers in the subject list.`);
  if (!Array.isArray(input.folds) || !input.folds.length || input.folds.length > 500) throw new Error('List 1–500 folds.');
  const repeats = new Map();
  let intersections = 0, unknown = 0, incomplete = 0, nontraining = 0;
  for (const record of input.folds) {
    if (!record || !Number.isInteger(record.repeat) || record.repeat < 0 || !Number.isInteger(record.fold) || record.fold < 0 || record.fold >= input.k) throw new Error('Each fold needs a nonnegative repeat and a fold number from 0 to k−1.');
    if (!Array.isArray(record.train) || !Array.isArray(record.test) || !record.train.every(validId) || !record.test.every(validId)) throw new Error('Every fold needs train and test identifier arrays.');
    if (record.train.length + record.test.length > 20000) throw new Error('A fold contains too many identifiers.');
    if (!repeats.has(record.repeat)) repeats.set(record.repeat, {folds:new Set(), seen:new Map()});
    const group = repeats.get(record.repeat);
    if (group.folds.has(record.fold)) add('duplicate_fold', `Repeat ${record.repeat} includes fold ${record.fold} more than once.`);
    group.folds.add(record.fold);
    const train = new Set(record.train), test = new Set(record.test);
    if (train.size !== record.train.length || test.size !== record.test.length) add('duplicate_rows', `Repeat ${record.repeat}, fold ${record.fold} repeats identifiers within an array.`);
    intersections += [...train].filter(id => test.has(id)).length;
    unknown += [...new Set([...train,...test])].filter(id => !universe.has(id)).length;
    const union = new Set([...train,...test]);
    if ([...universe].some(id => !union.has(id))) incomplete++;
    for (const id of record.test) if (universe.has(id)) group.seen.set(id,(group.seen.get(id)||0)+1);
    if (record.preprocessing !== 'training_fold') nontraining++;
  }
  if (intersections) add('train_test_overlap', `${intersections} train/test intersection${intersections===1?'':'s'} across the listed folds.`);
  if (unknown) add('unknown_subjects', `${unknown} unknown identifier occurrences across fold unions.`);
  if (incomplete) add('incomplete_partition', `${incomplete} folds omit subjects from both train and test.`);
  if (nontraining) add('preprocessing_provenance', `${nontraining} folds do not declare training-fold-only preprocessing. This flag needs review; it does not itself prove leakage.`);
  const groups = [];
  for (const [repeat,group] of [...repeats].sort((a,b)=>a[0]-b[0])) {
    const missing = [...universe].filter(id => !group.seen.has(id)).length;
    const repeated = [...group.seen.values()].filter(count=>count!==1).length;
    if (group.folds.size !== input.k) add('missing_folds', `Repeat ${repeat} has ${group.folds.size} of ${input.k} distinct folds.`);
    if (missing) add('missing_test_coverage', `Repeat ${repeat} has ${missing} subjects with no held-out prediction.`);
    if (repeated) add('repeated_test_coverage', `Repeat ${repeat} has ${repeated} subjects tested more than once.`);
    groups.push({repeat,folds:group.folds.size,subjects:universe.size,missing,repeated,testInstances:[...group.seen.values()].reduce((a,b)=>a+b,0)});
  }
  return {subjects:universe.size,k:input.k,listedFolds:input.folds.length,repeats:groups,issues,completeContract:issues.length===0,scope:'Structural complete-K-fold manifest checks only. No classifier execution, statistical validity, diagnosis or clinical certification.'};
}

export function exampleManifest(mode='complete') {
  const subjects=Array.from({length:100},(_,i)=>`example-${String(i+1).padStart(3,'0')}`);
  const folds=Array.from({length:5},(_,fold)=>({repeat:0,fold,train:subjects.filter((_,i)=>i%5!==fold),test:subjects.filter((_,i)=>i%5===fold),preprocessing:'training_fold'}));
  if(mode==='first') folds.splice(1);
  if(mode==='overlap') folds[0].train.push(folds[0].test[0]);
  if(mode==='global') for(const fold of folds) fold.preprocessing='global';
  return {description:'Authored public teaching example; no ABIDE participant identifiers.',subjects,k:5,folds};
}
