#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'public'
required=['index.html','speedrun/index.html','speedrun/capital-plan/index.html','speedrun/public-from-day-one/index.html','build/index.html','beamline/index.html','beamline/questions/index.html','beamline/papers/index.html','beamline/method/index.html','daily-meme/index.html','daily-meme/how-to-fork/index.html','markets/index.html','markets/uncertainty/index.html','markets/token-instruments/index.html','receipts/index.html','partners/index.html','partners/elevenlabs/index.html','partners/gildre/index.html']
class P(HTMLParser):
 def __init__(self): super().__init__(); self.title=''; self.in_title=False
 def handle_starttag(self,t,a):
  if t=='title': self.in_title=True
 def handle_endtag(self,t):
  if t=='title': self.in_title=False
 def handle_data(self,d):
  if self.in_title:self.title+=d
for rel in required:
 p=OUT/rel; assert p.exists(), rel
 q=P(); q.feed(p.read_text()); assert q.title, rel
for p in OUT.rglob('*.html'):
 text=p.read_text(); assert 'Build In Public University' in text, str(p); assert 'My GitHub Pages Notebook' not in text, str(p)
for target in ['/speedrun/','/build/','/beamline/','/daily-meme/','/markets/','/partners/','https://compete.metaspn.network/scoreboard','https://axiomreason.com/?utm_source=buildinpublicuniversity&amp;utm_medium=partner&amp;utm_campaign=axiom&amp;utm_content=hitchhiker','https://try.elevenlabs.io/ewgflby0876m','https://www.gildre.com/referral']:
 assert any(target in p.read_text() for p in OUT.rglob('*.html')), target
print(f'SITE_TEST_OK pages={len(list(OUT.rglob("*.html")))} required={len(required)}')
