"""Assemble local presentation parts without changing scientific evidence."""
from pathlib import Path
r=Path(__file__).resolve().parent/'site'
src=r.parent/'web-src'
s=(src/'page.html').read_text()
rects=[]
for repeat in range(4):
 for fold in range(10):
  x=8+fold*48;y=10+repeat*47
  rects.append(f'<rect class="{"retained" if fold==0 else "omitted"}" data-fold="{repeat*10+fold}" x="{x}" y="{y}" width="40" height="35" rx="5"><title>Repeat{repeat+1}, fold{fold+1}: {"retained" if fold==0 else "omitted by first-fold accounting"}</title></rect>')
svg='<svg viewBox="0 0 488 202" role="img" aria-label="Four rows of ten folds. First-fold accounting retains only the first tile in each row; complete accounting includes all forty."><defs><linearGradient id="trace-line"><stop stop-color="#8d3446"/><stop offset="1" stop-color="#335b69"/></linearGradient></defs><g>'+''.join(rects)+'</g><path class="draw-line" d="M28 0v198M28 194H480" stroke="url(#trace-line)" stroke-width="2" fill="none" aria-hidden="true"/></svg>'
values={'APP_STYLE':(src/'style.css').read_text(),'DATA_SHA':(r/'data-hash.txt').read_text().strip(),'FOLD_SVG':svg,'EDITOR_INFRA':(src/'editor-infrastructure.html').read_text(),'DIRECTION_BUTTONS':''.join(f'<button data-d="{i}" aria-label="Direction {i+1}" aria-pressed="{str(i==0).lower()}">{i+1}</button>' for i in range(8))}
for key,value in values.items():s=s.replace('@@'+key+'@@',value)
assert '@@' not in s
(r/'index.html').write_text(s)
print('Built presentation; study inputs and outputs unchanged')
