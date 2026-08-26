#!/usr/bin/env python3
from html import escape
from pathlib import Path
import re, shutil
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'site/pages'; OUT=ROOT/'public'
NAV=[('Speedrun','/speedrun/'),('Build','/build/'),('Beamline','/beamline/'),('Daily Meme','/daily-meme/'),('Markets','/markets/'),('Partners','/partners/')]
def parse(p):
    text=p.read_text(); meta={}; body=text
    if text.startswith('---'):
        _,front,body=text.split('---',2)
        for line in front.strip().splitlines():
            if ':' in line:
                k,v=line.split(':',1); meta[k.strip()]=v.strip().strip('\"')
    return meta,body.strip()
def inline(s):
    s=escape(s,quote=False)
    s=re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
    return s
def md(body):
    lines=body.splitlines(); out=[]; i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip(): i+=1; continue
        m=re.match(r'^(#{1,6})\s+(.+)$',line)
        if m: out.append(f'<h{len(m.group(1))}>{inline(m.group(2))}</h{len(m.group(1))}>')
        elif line.startswith('> '): out.append(f'<blockquote>{inline(line[2:])}</blockquote>')
        elif line.startswith('- '):
            items=[]
            while i<len(lines) and lines[i].startswith('- '): items.append('<li>'+inline(lines[i][2:])+'</li>'); i+=1
            out.append('<ul>'+''.join(items)+'</ul>'); continue
        elif re.match(r'^\d+ — ',line): out.append('<p class=\"step\">'+inline(line)+'</p>')
        else:
            para=[line]
            while i+1<len(lines) and lines[i+1].strip() and not re.match(r'^(#{1,6})\s|^> |^- |^\d+ — ',lines[i+1]): i+=1; para.append(lines[i])
            out.append('<p>'+inline(' '.join(para))+'</p>')
        i+=1
    return '\n'.join(out)
def layout(meta,content):
    title=escape(meta.get('title','Build In Public University')); kind=escape(meta.get('kind','page')); accent=escape(meta.get('accent','ink')); slug=meta.get('slug','index'); summary=escape(meta.get('summary','Build In Public University.'))
    active=('/'+slug.split('/')[0]+'/') if slug!='index' else '/'
    nav=''.join(f'<a class=\"{"active" if href==active else ""}\" href=\"{href}\">{label}</a>' for label,href in NAV)
    canonical='/' if slug=='index' else '/'+slug+'/'
    return f'''<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><title>{title} — Build In Public University</title><meta name=\"description\" content=\"{summary}\"><link rel=\"canonical\" href=\"{canonical}\"><meta property=\"og:title\" content=\"{title} — Build In Public University\"><meta property=\"og:description\" content=\"{summary}\"><meta property=\"og:type\" content=\"website\"><meta name=\"twitter:card\" content=\"summary\"><link rel=\"stylesheet\" href=\"/styles.css\"></head><body class=\"accent-{accent}\"><header class=\"site-header\"><a class=\"wordmark\" href=\"/\">BIPU<span> / UNIVERSITY</span></a><nav>{nav}</nav></header><main><div class=\"kind\">{kind.upper()}</div><article>{content}</article></main><footer><div><a class=\"wordmark\" href=\"/\">BUILD IN PUBLIC UNIVERSITY</a><p>Build fast. Measure honestly. Publish the miss.</p></div><div class=\"footer-links\"><a href=\"/about/\">About</a><a href=\"/receipts/\">Receipts</a><a href=\"/partners/\">Partners</a><a href=\"/daily-meme/how-to-fork/\">Fork The Daily Meme</a></div><div class=\"boundary\">Public where it can be. Private where it must be. Corrected when the evidence changes.</div></footer></body></html>'''
def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    count=0
    for p in sorted(SRC.glob('*.md')):
        meta,body=parse(p); slug=meta.get('slug',p.stem); target=OUT/'index.html' if slug=='index' else OUT/slug/'index.html'; target.parent.mkdir(parents=True,exist_ok=True); target.write_text(layout(meta,md(body))); count+=1
    shutil.copy(ROOT/'site/styles.css',OUT/'styles.css')
    (OUT/'_redirects').write_text('/topics/ /build/ 301\n/articles/ /build/ 301\n/failure-modes/ /receipts/ 301\n/tools/ /speedrun/ 301\n')
    print(f'built {count} pages into {OUT}')
if __name__=='__main__': main()
