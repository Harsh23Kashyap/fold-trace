"""Package only the committed public runtime; never source templates or private data."""
from pathlib import Path
import hashlib,json,shutil
R=Path(__file__).resolve().parent;out=R/'public-site';assert not out.exists(),'Use a clean build directory'
manifest=json.loads((R/'WEBSITE_RELEASE.json').read_text());out.mkdir()
for name,sha in manifest.items():
 source=R/name;assert source.is_file() and hashlib.sha256(source.read_bytes()).hexdigest()==sha
 relative=Path(name).relative_to('site');assert '..' not in relative.parts
 target=out/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
assert len([p for p in out.rglob('*') if p.is_file()])==len(manifest)
print('Packaged',len(manifest),'runtime files; participant data and source templates excluded')
