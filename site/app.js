import {auditManifest,exampleManifest} from './audit.js';
const $=id=>document.getElementById(id);
const state={k:10,repeats:4,direction:0};
let evidence=null,domain=10,selectedTile=0,motionTimer=null,currentAudit=null,clearedInput=null,auditSerial=0;
const fmt=new Intl.NumberFormat('en-US');
const number=value=>fmt.format(value);
const pp=value=>`${value<0?'−':'+'}${Math.abs(value).toFixed(3)} pp`;
const armNames={first_fold_global:'First fold only',complete_global:'All folds, global PCA',complete_training:'All folds, training PCA'};
const svgNS='http://www.w3.org/2000/svg';
const create=(tag,text)=>{const el=document.createElement(tag);if(text!==undefined)el.textContent=text;return el;};
async function sha256(text){return [...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(text)))].map(x=>x.toString(16).padStart(2,'0')).join('');}
function show(id, title) {
  $(id).hidden = false;
  const heading = $(title);
  heading.focus({ preventScroll: true });
  heading.scrollIntoView({ block: 'start' });
}
function stopMotion(){clearTimeout(motionTimer);motionTimer=null;$('ribbon').classList.remove('replaying');$('stop-motion').disabled=true;}
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)');
reducedMotion.addEventListener('change',stopMotion);
document.addEventListener('focusin',stopMotion);
for(const name of ['openEditor','openSourceEditor']){const open=window[name];window[name]=function(...args){stopMotion();const result=open.apply(this,args);$('fold-status').contentEditable='false';return result;};}
const cancelPresentation=window.cancelEdits;
window.cancelEdits=function(...args){const result=cancelPresentation.apply(this,args);setTile();return result;};

$('replay').addEventListener('click',()=>{stopMotion();if(matchMedia('(prefers-reduced-motion: reduce)').matches){$('fold-status').textContent='Reduced motion: the complete static coverage diagram remains visible.';return;}$('ribbon').classList.add('replaying');$('stop-motion').disabled=false;motionTimer=setTimeout(stopMotion,2800);});
$('stop-motion').addEventListener('click',stopMotion);
document.addEventListener('visibilitychange',()=>{if(document.hidden)stopMotion();});
new IntersectionObserver(entries=>{if(!entries[0].isIntersecting)stopMotion();}).observe($('ribbon'));
function setTile(){
 document.querySelectorAll('[data-fold]').forEach((tile,i)=>tile.classList.toggle('selected-fold',i===selectedTile));
 const repeat=Math.floor(selectedTile/10),fold=selectedTile%10;
 const record=evidence?.folds.find(r=>r.arm==='global_complete'&&r.k===10&&r.repeat===repeat&&r.fold===fold);
 $('fold-status').textContent=`Repeat ${repeat+1}, fold ${fold+1}: ${fold===0?'retained by both accounting methods':'omitted by first-fold accounting'}${record?`; complete accounting includes ${record.test_rows} held-out rows here`:'.'}`;
}
$('next-fold').addEventListener('click',()=>{stopMotion();selectedTile=(selectedTile+1)%40;setTile();});
function themeLabel(){$('theme').removeAttribute('aria-label');$('theme').textContent=document.body.classList.contains('dark')?'Light theme':'Dark theme';$('theme').setAttribute('aria-pressed',String(document.body.classList.contains('dark')));}
$('theme').addEventListener('click',()=>{document.body.classList.toggle('dark');themeLabel();if(evidence)renderStudy();});
themeLabel();
function revealLinkedPanel() {
  if (location.hash === '#desk-title') show('overview', 'desk-title');
  if (location.hash === '#review') openReview();
}

function followPanelLink(event) {
  event.preventDefault();
  const fragment = event.currentTarget.hash;
  if (location.hash !== fragment) history.pushState(null, '', fragment);
  revealLinkedPanel();
}

function closePanel(id, fragment, opener) {
  $(id).hidden = true;
  if (location.hash === fragment) {
    const url = new URL(location.href);
    url.hash = '';
    history.replaceState(null, '', url);
  }
  $(opener).focus();
}

$('open-study').addEventListener('click', () => show('overview', 'desk-title'));
$('close-study').addEventListener('click', () => closePanel('overview', '#desk-title', 'open-study'));
document.querySelector('.skip').addEventListener('click', followPanelLink);
function openReview() {
  show('review', 'review-title');
  if (!$('manifest-json').value) setExample('complete');
}
$('open-review').addEventListener('click', openReview);
$('nav-review').addEventListener('click', followPanelLink);
$('close-review').addEventListener('click', () => closePanel('review', '#review', 'open-review'));
window.addEventListener('hashchange', revealLinkedPanel);
for(const [container,key,attribute] of [['fold-options','k','k'],['repeat-options','repeats','r'],['direction-options','direction','d']]){
 $(container).addEventListener('click',event=>{const button=event.target.closest('button');if(!button)return;state[key]=Number(button.dataset[attribute]);renderStudy();});
}
function plotMark(value,color){
 const svg=document.createElementNS(svgNS,'svg');svg.setAttribute('viewBox','0 0 500 36');svg.setAttribute('role','img');svg.setAttribute('aria-label',pp(value));
 const line=document.createElementNS(svgNS,'path');line.setAttribute('d','M10 18H490M250 4V32');line.setAttribute('stroke',getComputedStyle(document.body).getPropertyValue('--line').trim());line.setAttribute('stroke-width','1');svg.append(line);
 const position=250+value/domain*240;
 const interval=document.createElementNS(svgNS,'path');interval.setAttribute('d',`M250 18H${position}`);interval.setAttribute('stroke',color);interval.setAttribute('stroke-width','3');svg.append(interval);
 const point=document.createElementNS(svgNS,'circle');point.setAttribute('cx',String(position));point.setAttribute('cy','18');point.setAttribute('r','6');point.setAttribute('fill',color);svg.append(point);return svg;
}
function renderStudy(){
 if(!evidence)return;
 for(const [container,key,attribute] of [['fold-options','k','k'],['repeat-options','repeats','r'],['direction-options','direction','d']])for(const button of $(container).querySelectorAll('button'))button.setAttribute('aria-pressed',String(Number(button.dataset[attribute])===state[key]));
 const selected=evidence.analysis.settings.filter(s=>s.k===state.k&&s.repeats===state.repeats&&s.direction===state.direction);
 if(selected.length!==3)throw new Error('The selected setting is incomplete.');
 const style=getComputedStyle(document.body);const colors=[style.getPropertyValue('--accent').trim(),style.getPropertyValue('--slate').trim(),style.getPropertyValue('--ink').trim()];
 $('comparison-plot').replaceChildren();$('comparison-rows').replaceChildren();$('test-rows').replaceChildren();
 selected.forEach((r,i)=>{
  const row=create('div');row.className='chart-row';const label=create('span',armNames[r.arm]);label.className='chart-label';const value=create('span',pp(r.paired_accuracy_contrast_pp));value.className='chart-value';row.append(label,plotMark(r.paired_accuracy_contrast_pp,colors[i]),value);$('comparison-plot').append(row);
  const tr=create('tr');for(const [j,text] of [armNames[r.arm],number(r.held_out_instances),number(r.positive_correct),number(r.negative_correct),pp(r.paired_accuracy_contrast_pp)].entries())tr.append(create(j===0?'th':'td',text));$('comparison-rows').append(tr);
  const test=create('tr'),t=r.descriptive_fold_tests;for(const [j,text] of [armNames[r.arm],String(t.fold_count),t.uncorrected_p===null?'Undefined':t.uncorrected_p.toPrecision(4),t.corrected_p===null?'Undefined':t.corrected_p.toPrecision(4)].entries())test.append(create(j===0?'th':'td',text));$('test-rows').append(test);
 });
 const first=selected.find(r=>r.arm==='first_fold_global'),full=selected.find(r=>r.arm==='complete_global');
 $('comparison-summary').textContent=`${state.k} folds · ${state.repeats} repeat${state.repeats===1?'':'s'} · direction ${state.direction+1}. First-fold accounting uses ${number(first.held_out_instances)} of ${number(full.held_out_instances)} held-out instances (${(100*first.held_out_instances/full.held_out_instances).toFixed(2)}%). Its contrast differs by ${pp(first.paired_accuracy_contrast_pp-full.paired_accuracy_contrast_pp)} from complete accounting of the same predictions.`;
 $('comparison-axis').replaceChildren(...[-domain,0,domain].map(x=>create('span',`${x} pp`)));
}
async function loadEvidence(){
 $('load-state').textContent='Loading and checking the saved aggregate evidence…';$('retry-data').hidden=true;
 try{
  const response=await fetch('study.json',{cache:'no-cache'});if(!response.ok)throw new Error(`Evidence request returned ${response.status}.`);
  const text=await response.text();const expected=document.querySelector('meta[name="study-sha256"]').content;
  if(await sha256(text)!==expected)throw new Error('The saved evidence checksum does not match this release.');
  const data=JSON.parse(text);
  if(data.version!==1||data.analysis.settings.length!==216||data.folds.length!==141||!data.validation.passed||!data.reproduction.passed||data.inputs.eligible_subjects!==989)throw new Error('The evidence projection is incomplete.');
  if(data.analysis.settings.some(s=>!Number.isFinite(s.paired_accuracy_contrast_pp)||s.held_out_instances<=0))throw new Error('The comparison contains an invalid value.');
  evidence=data;domain=Math.ceil(Math.max(2,...data.analysis.settings.map(s=>Math.abs(s.paired_accuracy_contrast_pp)))/5)*5;
  renderStudy();setTile();$('reference-rows').replaceChildren();
  for(const r of data.analysis.full_svd_reference){const tr=create('tr');for(const [i,text] of [r.fold+1,r.held_out_rows,r.base_prediction_disagreements,`${r.positive_prediction_disagreements.reduce((a,b)=>a+b,0)} / ${r.negative_prediction_disagreements.reduce((a,b)=>a+b,0)}`].entries())tr.append(create(i===0?'th':'td',String(text)));$('reference-rows').append(tr);}
  $('load-state').textContent='Saved evidence checksum passed. All 216 settings are available.';
 }catch(error){evidence=null;$('load-state').textContent=`${error.message} Retry to load this release again. The local manifest reviewer remains available.`;$('retry-data').hidden=false;}
}
$('retry-data').addEventListener('click',loadEvidence);
function invalidateAudit(){auditSerial++;currentAudit=null;$('export-review').disabled=true;$('audit-result').hidden=true;$('review-empty').hidden=false;$('review-empty').textContent='Input changed. Run the checks to produce a current review.';}
function setExample(mode){$('manifest-json').value=JSON.stringify(exampleManifest(mode),null,2);$('manifest-file').value='';invalidateAudit();$('audit-status').textContent='Authored example loaded. This is not participant data.';}
for(const button of document.querySelectorAll('[data-example]'))button.addEventListener('click',()=>setExample(button.dataset.example));
$('manifest-json').addEventListener('input',invalidateAudit);
$('manifest-file').addEventListener('change',async event=>{
 const file=event.target.files[0];if(!file)return;
 invalidateAudit();
 if(file.size>2*1024*1024){event.target.value='';$('audit-status').textContent='The file is larger than 2 MB and was not opened. The JSON field is unchanged. Open a smaller file or check the JSON field again.';return;}
 const serial=++auditSerial;
 try{const text=await file.text();if(serial!==auditSerial)return;$('manifest-json').value=text;invalidateAudit();$('audit-status').textContent='Local file opened. Run the checks; no file content was uploaded.';}
 catch{$('audit-status').textContent='The file could not be read. Try opening it again.';}
});
$('run-audit').addEventListener('click',async()=>{
 const raw=$('manifest-json').value,serial=++auditSerial;$('export-review').disabled=true;currentAudit=null;
 try{
  if(new TextEncoder().encode(raw).length>2*1024*1024)throw new Error('The input exceeds the 2 MB limit.');
  if(!raw.trim())throw new Error('Load an example or enter a complete K-fold JSON manifest first.');
  const result=auditManifest(JSON.parse(raw));const inputHash=await sha256(raw);if(serial!==auditSerial||$('manifest-json').value!==raw)return;
  currentAudit={...result,inputSha256:inputHash};$('review-empty').hidden=true;$('audit-result').hidden=false;$('audit-verdict').textContent=result.completeContract?'Listed structural contracts pass':`${result.issues.length} review flag${result.issues.length===1?'':'s'}`;
  $('audit-counts').textContent=`${number(result.subjects)} subjects · ${result.listedFolds} listed fold${result.listedFolds===1?'':'s'} · ${result.repeats.length} repeat${result.repeats.length===1?'':'s'}.`;
  $('audit-issues').replaceChildren(...(result.issues.length?result.issues.map(issue=>create('li',issue.message)):[create('li','Every listed subject has exactly one held-out assignment in each repeat; partitions are complete and disjoint, with training-fold preprocessing declared.')]));
  $('audit-repeat-rows').replaceChildren();for(const row of result.repeats){const tr=create('tr');for(const [i,text] of [row.repeat,`${row.folds}/${result.k}`,row.missing,row.repeated].entries())tr.append(create(i===0?'th':'td',String(text)));$('audit-repeat-rows').append(tr);}
  $('audit-status').textContent='Local checks complete. The export contains aggregate checks and the input hash, not the manifest.';$('export-review').disabled=false;
 }catch(error){$('audit-result').hidden=true;$('review-empty').hidden=false;$('review-empty').textContent='No current review is available.';$('audit-status').textContent=error instanceof SyntaxError?'JSON could not be parsed. Check the syntax or load an authored example.':error.message;}
});
$('clear-manifest').addEventListener('click',()=>{clearedInput=$('manifest-json').value;$('manifest-json').value='';$('manifest-file').value='';invalidateAudit();$('undo-manifest').disabled=false;$('audit-status').textContent='Input cleared. Undo can restore it until this page is closed.';});
$('undo-manifest').addEventListener('click',()=>{if(clearedInput===null)return;$('manifest-json').value=clearedInput;clearedInput=null;invalidateAudit();$('undo-manifest').disabled=true;$('audit-status').textContent='Input restored. Run the checks again.';});
try{$('review-note').value=localStorage.getItem('fold-trace/review-note')||'';}catch{}
$('save-note').addEventListener('click',()=>{try{localStorage.setItem('fold-trace/review-note',$('review-note').value);$('note-status').textContent='Note saved in this browser.';}catch{$('note-status').textContent='Local storage is unavailable. Export the memo to keep your note.';}});
$('export-review').addEventListener('click',()=>{
 if(!currentAudit)return;const memo={application:'Fold Trace',review:currentAudit,personalNote:$('review-note').value,studyProtocolSha256:evidence?.protocol_sha256||null,authoredExampleWarning:'Public examples are authored fixtures, separate from the ABIDE study.',privacy:'Original manifest and identifier lists are not copied. Your personal note is included.'};
 const url=URL.createObjectURL(new Blob([JSON.stringify(memo,null,2)+'\n'],{type:'application/json'}));const a=create('a');a.href=url;a.download='fold-trace-review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);$('note-status').textContent='Review memo exported. Original manifest excluded.';
});
$('copy-runbook').addEventListener('click',async()=>{const button=$('copy-runbook');try{await navigator.clipboard.writeText(button.previousElementSibling.textContent);button.textContent='Copied';setTimeout(()=>button.textContent='Copy commands',2000);}catch{button.textContent='Select the commands to copy manually';}});
window.downloadEdits = async function () {
    const content = document.getElementById("ui-content");
    const snapshot = document.querySelector("main").cloneNode(true);
    const liveControls = document.querySelector("main").querySelectorAll("input,select,textarea");
    snapshot.querySelectorAll("input,select,textarea").forEach((copy, i) => {
      const live = liveControls[i];
      if (copy.id === "manifest-json") copy.textContent = `Original manifest excluded from this snapshot. Input SHA-256: ${currentAudit?.inputSha256 || 'not reviewed'}.`;
      else if (copy.type === "file") copy.removeAttribute("value");
      else if (copy.tagName === "TEXTAREA") copy.textContent = live.value;
      else if (copy.tagName === "SELECT") [...copy.options].forEach((option, j) => option.toggleAttribute("selected", live.options[j].selected));
      else { copy.setAttribute("value", live.value); copy.toggleAttribute("checked", live.checked); }
    });
    snapshot
      .querySelectorAll("button,input,select,textarea")
      .forEach((el) => (el.disabled = true));
    const notice = document.createElement("p");
    notice.textContent =
      "Static presentation snapshot. Controls are inactive; use the original application to change the review. Font files load from the original site.";
    snapshot.prepend(notice);
    snapshot.querySelectorAll("[contenteditable]").forEach(el => el.removeAttribute("contenteditable"));
    snapshot.querySelectorAll("script").forEach(el => el.remove());
    snapshot.querySelectorAll("*").forEach(el => { for (const a of Array.from(el.attributes)) if (a.name.startsWith("on")) el.removeAttribute(a.name); });
    const styleEl = document.getElementById("app-style");
    const html =
      '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>' +
      document.title +
      "</title>\n<style>\n" +
      (styleEl ? styleEl.textContent.replace(/url\(([^)]+)\)/g, (_match, raw) => { const path = raw.trim().replace(/^[\"\']|[\"\']$/g, ""); return `url("${new URL(path, location.href).href}")`; }) : "") +
      "\n</style>\n</head>\n<body class=\"" + (document.body.classList.contains("dark") ? "dark" : "") + "\" style=\"--font-scale:" + (document.documentElement.style.getPropertyValue("--font-scale") || "1") + "\">\n" +
      snapshot.innerHTML +
      "\n</body>\n</html>";
    const blob = new Blob([html], { type: "text/html" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download =
      (document.title || "page").replace(/[^a-z0-9-]/gi, "-").toLowerCase() +
      ".html";
    a.click();
    URL.revokeObjectURL(url);
  };
// Keep source editing within its dialog; restore the invoking control on close.
(() => {
  const open = window.openSourceEditor, close = window.closeSourceEditor;
  let focus, inert = [];
  window.openSourceEditor = function () {
    focus = document.activeElement;
    open();
    const modal = $('ui-editor-modal');
    inert = [...document.body.children].filter(el => el !== modal && !el.inert);
    inert.forEach(el => el.inert = true);
    $('editor-area').focus();
  };
  window.closeSourceEditor = function () {
    close(); inert.forEach(el => el.inert = false); inert = [];
    focus?.focus();
  };
  document.addEventListener('keydown', event => {
    const modal = $('ui-editor-modal');
    if (getComputedStyle(modal).display === 'none' || event.key !== 'Tab') return;
    const controls = [...modal.querySelectorAll('button,textarea,input,select,[tabindex="0"]')].filter(el => !el.disabled && el.getClientRects().length);
    const position = controls.indexOf(document.activeElement);
    event.preventDefault(); event.stopImmediatePropagation();
    controls[(position + (event.shiftKey ? -1 : 1) + controls.length) % controls.length]?.focus();
  }, true);
  document.querySelectorAll('#ui-edit-bar select').forEach(select => {
    select.setAttribute('aria-label', select.getAttribute('onchange')?.includes('applyFont') ? 'Presentation font' : 'Presentation heading');
  });
})();
$('ui-editor-modal').setAttribute('role','dialog');
$('ui-editor-modal').setAttribute('aria-modal','true');
$('ui-editor-modal').setAttribute('aria-label','Presentation source editor');
$('editor-area').setAttribute('aria-label','Presentation source');
document.querySelectorAll('.table-scroll').forEach(region=>{region.tabIndex=0;region.setAttribute('role','region');region.setAttribute('aria-label',region.querySelector('caption')?.textContent||'Comparison results');});
await import('./presentation.js');
loadEvidence();

revealLinkedPanel();
