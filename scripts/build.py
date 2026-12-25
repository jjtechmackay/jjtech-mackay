#!/usr/bin/env python3
"""Build the static site and include newly uploaded gallery media automatically."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
import json,re,shutil
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'
config=json.loads((SITE/'gallery.json').read_text())
html=(SITE/'index.html').read_text()
photos=list(config['photos']); videos=list(config['videos'])
known={p['src'] for p in photos};known.add(config['hero'])
for p in sorted((SITE/'assets').iterdir()):
 src='assets/'+p.name
 if src in known or re.match(r'video-\d+\.jpg$',p.name):continue
 if p.suffix.lower() in {'.webp','.jpg','.jpeg','.png'}:
  photos.append({'src':src,'alt':'JJTECH LED screen event setup','caption':'Event gallery'})
existing={v['src'] for v in videos}
for p in sorted((SITE/'assets').glob('*.mp4')):
 if 'assets/'+p.name not in existing:videos.append({'src':'assets/'+p.name,'title':'Event highlights'})
for item in photos+videos:
 path=(SITE/item['src']).resolve()
 assert path.is_relative_to(SITE.resolve()) and path.is_file(),f"Missing or invalid media: {item['src']}"
figures=[]
for p in photos:
 figures.append(f'<figure class="shot"><button aria-label="Enlarge event photo"><img loading="lazy" decoding="async" src="{escape(p["src"],quote=True)}" alt="{escape(p["alt"],quote=True)}"></button><figcaption><b>{escape(p["caption"])}</b></figcaption></figure>')
html=re.sub(r'(<div class="gallery">).*?(</div>\s*</div>\s*</section>)',lambda m:m[1]+'\n'+'\n'.join(figures)+'\n'+m[2],html,count=1,flags=re.S)
clips=[]
for v in videos:
 poster=f' poster="{escape(v["poster"],quote=True)}"' if v.get('poster') else ''
 clips.append(f'<article><video controls playsinline preload="none"{poster} aria-label="{escape(v["title"],quote=True)}"><source src="{escape(v["src"],quote=True)}" type="video/mp4">Your browser does not support embedded video.</video><h3>{escape(v["title"])}</h3></article>')
html=re.sub(r'(<div class="videos">).*?(</div>\s*</section>)',lambda m:m[1]+'\n'+'\n'.join(clips)+'\n'+m[2],html,count=1,flags=re.S)
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for key,value in attrs:
   if key not in ('src','href','poster') or not value:continue
   if value.startswith(('http:','https:','mailto:','tel:','#','data:')):continue
   path=SITE/value.split('?')[0].split('#')[0]
   assert path.is_file(),f'Missing local link: {value}'
Check().feed(html)
out=ROOT/'build'
if out.exists():shutil.rmtree(out)
shutil.copytree(SITE,out);(out/'index.html').write_text(html);(out/'.nojekyll').touch()
print(f'Build verified: {len(photos)} gallery photos, {len(videos)} videos; hero preserved.')
