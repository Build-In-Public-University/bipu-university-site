import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; pages={}
for p in (ROOT/'site/pages').glob('*.md'):
 text=p.read_text(); slug=next((x.split(':',1)[1].strip().strip('"') for x in text.splitlines() if x.startswith('slug:')),''); pages[slug]=p
model=json.loads((ROOT/'site/data/coverage.json').read_text()); missing=[]
for pillar in model['pillars']:
 for req in pillar['required']:
  if not any(slug==req or slug.endswith('/'+req) or slug==pillar['slug']+'/'+req for slug in pages): missing.append((pillar['slug'],req))
print('CONTENT_GAPS_OK missing='+str(len(missing)))
for x in missing: print(x[0]+'/'+x[1])
