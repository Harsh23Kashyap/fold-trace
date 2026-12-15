"""Verify frozen public science and every runtime body before publication."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
science=json.loads((R/'SCIENCE_SEAL.json').read_text())['files'];runtime=json.loads((R/'WEBSITE_RELEASE.json').read_text())
for manifest in [science,runtime]:
 for name,sha in manifest.items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==sha,name
assert set(runtime)=={str(p.relative_to(R)) for p in (R/'site').rglob('*') if p.is_file()}
assert not (R/'private-data').exists() or not (R/'.publication-snapshot').exists()
print(json.dumps({'passed':True,'protected_public_scientific_files':len(science),'runtime_files':len(runtime),'scope':'Hash and runtime allowlist verification; local clinical-study reconstruction is separate.'}))
