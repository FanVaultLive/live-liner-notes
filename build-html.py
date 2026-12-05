from pathlib import Path
import html, re, json, hashlib, shutil, os
import mistune
from xml.etree.ElementTree import Element, SubElement, tostring
p=Path(__file__).resolve().parent
out=p/'_site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
md=mistune.create_markdown(escape=True)
welcome=(p/'welcome.md').read_text(encoding='utf-8')
title=welcome.splitlines()[0].lstrip('# ').strip()
subtitle=next((s.strip('* ') for s in welcome.splitlines() if s.startswith('**')), '')
cover=re.search(r'!\[[^\]]*\]\((images/[^)\n]+)\)',welcome)
audio=re.search(r'\[Audio\]\((music/[^)\n]+\.wav)\)',welcome)
def safe_file(match):
 if not match:return None
 f=(p/match[1]).resolve()
 return match[1] if f.is_relative_to(p) and f.is_file() else None
def shell(t,b,prefix=''):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+html.escape(t)+'</title><link rel="stylesheet" href="'+prefix+'style.css"><link rel="alternate" type="application/rss+xml" href="'+prefix+'feed.xml"></head><body><header><a href="'+prefix+'index.html">Live Liner Notes</a></header><main class="wrap">'+b+'<footer>Open Fandom · <a href="'+prefix+'README.html">Make it yours</a> · <a href="'+prefix+'credits.html">Provenance</a></footer></main></body></html>'
nav=[('The Music','track-list'),('Live Liner Notes','liner-notes'),('Meet the Artist','artist'),('Artwork Gallery','gallery'),('Collectible Cards','cards/index'),('Backstage','backstage/index'),('Follow & Respond','follow'),('Credits & Provenance','credits'),('Make It Yours','README')]
for f in sorted(p.rglob('*.md')):
 if any(x.startswith('.') or x=='_site' for x in f.relative_to(p).parts):continue
 rel=f.relative_to(p); dest=out/rel.with_suffix('.html'); dest.parent.mkdir(parents=True,exist_ok=True)
 source=f.read_text(encoding='utf-8')
 if f.name=='welcome.md':source=re.sub(r'(?m)^\[Audio\]\(.*\)\s*$', '', source)
 body=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',md(source))
 dest.write_text(shell(f.stem,'<article class="page">'+body+'</article>','../'*(len(rel.parts)-1)),encoding='utf-8')
 # Preserve source Markdown but do not add a visible audio download link.
 shutil.copy2(f,out/rel)
for folder in ['images','music']:
 shutil.copytree(p/folder,out/folder,dirs_exist_ok=True)
shutil.copy2(p/'style.css',out/'style.css')
intro=next((s for s in welcome.splitlines()[1:] if s.strip() and not s.startswith(('#','*','!','[','-'))),'')
cover_path=safe_file(cover)
audio_path=safe_file(audio)
player='<audio controls controlsList="nodownload" preload="none" src="'+html.escape(audio_path,quote=True)+'"></audio>' if audio_path else '<p>Introductory audio coming soon.</p>'
drop=re.search(r'\[(JOIN DROP[^\]]*)\]\((https://[^)\s]+)\)',welcome)
cta='<a class="button" href="'+html.escape(drop[2],quote=True)+'">'+html.escape(drop[1])+'</a>' if drop else '<p>JOIN DROP · Coming soon</p>'
if drop and 'coming soon' in drop[1].lower():cta='<p><strong>'+html.escape(drop[1])+'</strong> · <a href="'+html.escape(drop[2],quote=True)+'">Visit FanVault Live</a></p>'
hero='<section class="hero">'+('<img alt="Album artwork" src="'+html.escape(cover_path,quote=True)+'">' if cover_path else '')+'<div><div class="kicker">Live Liner Notes</div><h1>'+html.escape(title)+'</h1><p class="lead">'+html.escape(subtitle)+'</p><p>'+html.escape(intro)+'</p>'+player+cta+'<p><a href="feed.xml">Follow via RSS</a></p></div></section>'
details=re.sub(r'(?m)^!\[.*\]\(.*\)\s*$|^\[Audio\]\(.*\)\s*$|^\[JOIN DROP.*\]\(.*\)\s*$|^\[Follow via RSS\]\(.*\)\s*$','',welcome)
details=details.split('## ',1)
tiles=''.join('<a class="tile" href="'+u+'.html"><h3>'+html.escape(t)+'</h3></a>' for t,u in nav)
(out/'index.html').write_text(shell(title,hero+('<article class="page">'+md('## '+details[1])+'</article>' if len(details)>1 else '')+'<h2>Inside the album</h2><div class="tiles">'+tiles+'</div>'),encoding='utf-8')
repo=os.environ.get('GITHUB_REPOSITORY','FanVaultLive/live-liner-notes')
owner,name=repo.split('/')
base='https://'+owner.lower()+'.github.io/'+('' if name.lower()==owner.lower()+'.github.io' else name+'/')
rss=Element('rss',version='2.0'); ch=SubElement(rss,'channel')
for k,v in [('title',title+' — Live Liner Notes'),('link',base),('description',subtitle)]:SubElement(ch,k).text=v
item=SubElement(ch,'item')
for k,v in [('title','Backstage — coming soon'),('link',base+'backstage/index.html'),('guid',base+'backstage/index.html'),('description','Follow upcoming announcements.')]:SubElement(item,k).text=v
(out/'feed.xml').write_bytes(tostring(rss,encoding='utf-8',xml_declaration=True))
collection=[{'title':t,'url':base+u+'.html','markdown':base+u+'.md'} for t,u in nav]
(out/'collection.json').write_text(json.dumps(collection,indent=2),encoding='utf-8')
op=Element('opml',version='2.0');SubElement(SubElement(op,'head'),'title').text=title;body=SubElement(op,'body')
for e in collection:SubElement(body,'outline',text=e['title'],type='link',url=e['url'])
(out/'collection.opml').write_bytes(tostring(op,encoding='utf-8',xml_declaration=True))
manifest={'note':'File integrity only; not independent rights verification','files':{f.relative_to(out).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(out.rglob('*')) if f.is_file()}}
for dest in [p/'provenance.json',out/'provenance.json']:dest.write_text(json.dumps(manifest,indent=2),encoding='utf-8')
