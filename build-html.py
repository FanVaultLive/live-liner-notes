from pathlib import Path
import html, re, json, hashlib, shutil, os, zipfile, tempfile
from urllib.parse import quote
import mistune
from xml.etree.ElementTree import Element, SubElement, tostring
p=Path(__file__).resolve().parent
out=p/'_site'
if out.exists(): shutil.rmtree(out)
out.mkdir()
md=mistune.create_markdown(escape=True)
def size_images(body):
    def apply(match):
        alt=match[2]
        parsed=re.fullmatch(r'(.*?)\|(small|medium|large|[0-9]{1,4})',alt,flags=re.I)
        if not parsed:return match.group()
        label, size=parsed.groups()
        size=size.lower()
        widths={'small':'35%','medium':'65%','large':'100%'}
        if size in widths:width=widths[size]
        elif 1 <= int(size) <= 2000:width=str(int(size))+'px'
        else:return match.group()
        return '<img'+match[1]+'alt="'+label+'"'+match[3]+' style="width:'+width+';height:auto;max-width:100%;max-height:none"'+match[4]+'>'
    return re.sub(r'<img(\s[^>]*?)alt="([^"]*)"([^>]*?)(\s*/?)>',apply,body)
welcome=(p/'welcome.md').read_text(encoding='utf-8')
title=welcome.splitlines()[0].lstrip('# ').strip()
subtitle=next((s.strip('* ') for s in welcome.splitlines() if s.startswith('**')), '')
cover=re.search(r'!\[[^\]]*\]\((images/[^)\n]+)\)',welcome)
audio=re.search(r'\[Audio\]\((music/[^)\n]+\.(?:wav|mp3|ogg|m4a))\)',welcome,re.I)
def safe_file(match):
 if not match:return None
 f=(p/match[1]).resolve()
 return match[1] if f.is_relative_to(p) and f.is_file() else None
def shell(t,b,prefix=''):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+html.escape(t)+'</title><link rel="stylesheet" href="'+prefix+'style.css"><link rel="alternate" type="application/rss+xml" href="'+prefix+'feed.xml"></head><body><header><a href="'+prefix+'index.html">Live Liner Notes</a></header><main class="wrap">'+b+'<footer>Open Fandom · <a href="'+prefix+'README.html">Make it yours</a> · <a href="'+prefix+'credits.html">Provenance</a></footer></main></body></html>'
nav=[('The Music','track-list'),('Live Liner Notes','liner-notes'),('Meet the Artist','artist'),('Artwork Gallery','gallery'),('Collectible Cards','cards/index'),('Backstage','backstage/index'),('Follow & Respond','follow'),('Credits & Provenance','credits'),('Make It Yours','README'),('Open Web Toolkit','toolkit')]
for f in sorted(p.rglob('*.md')):
 if any(x.startswith('.') or x=='_site' for x in f.relative_to(p).parts):continue
 rel=f.relative_to(p); dest=out/rel.with_suffix('.html'); dest.parent.mkdir(parents=True,exist_ok=True)
 source=f.read_text(encoding='utf-8')
 if f.name=='welcome.md':source=re.sub(r'(?m)^\[(?:Audio|Audio label)\]\(.*\)\s*$', '', source)
 body=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',size_images(md(source)))
 dest.write_text(shell(f.stem,'<article class="page">'+body+'</article>','../'*(len(rel.parts)-1)),encoding='utf-8')
 # Preserve source Markdown but do not add a visible audio download link.
 shutil.copy2(f,out/rel)
for folder in ['images','music']:
 shutil.copytree(p/folder,out/folder,dirs_exist_ok=True)
shutil.copy2(p/'style.css',out/'style.css')
# Render all introductory paragraphs with the same safe Markdown engine.
intro_lines=welcome.splitlines()[1:]
intro_lines=next((intro_lines[:i] for i,line in enumerate(intro_lines) if re.match(r'^#{2,6}\s',line)),intro_lines)
intro_lines=[line for line in intro_lines if line.strip() != '**'+subtitle+'**' and not re.fullmatch(r'\s*!\[[^\]]*\]\(images/[^)]+\)\s*',line) and not re.match(r'^\s*\[(?:Audio|Audio label|JOIN DROP[^\]]*|Follow via RSS)\]\(',line)]
intro_html=size_images(md('\n'.join(intro_lines)))
intro_html=re.sub(r'href="([^":#]+)\.md"',r'href="\1.html"',intro_html)
cover_path=safe_file(cover)
audio_path=safe_file(audio)
player='<audio controls controlsList="nodownload" preload="metadata" src="'+html.escape(audio_path,quote=True)+'"></audio>'+('<p class="notice">Original demonstration sample — not an Andy Koh recording.</p>' if audio_path.endswith('01-one-little-dot.mp3') else '') if audio_path else '<audio controls controlsList="nodownload" preload="none" aria-label="Introductory audio player"></audio><p class="notice">Introductory audio coming soon.</p>'
drop=re.search(r'\[(JOIN DROP[^\]]*)\]\((https://[^)\s]+)\)',welcome)
cta='<a class="button" href="'+html.escape(drop[2],quote=True)+'">'+html.escape(drop[1])+'</a>' if drop else '<p>JOIN DROP · Coming soon</p>'
if drop and 'coming soon' in drop[1].lower():cta='<p><strong>'+html.escape(drop[1])+'</strong> · <a href="'+html.escape(drop[2],quote=True)+'">Visit FanVault Live</a></p>'
hero='<section class="hero">'+('<img alt="Album artwork" src="'+html.escape(cover_path,quote=True)+'">' if cover_path else '')+'<div><div class="kicker">Live Liner Notes</div><h1>'+html.escape(title)+'</h1><p class="lead">'+html.escape(subtitle)+'</p>'+intro_html+player+cta+'<p><a href="feed.xml">Follow via RSS</a></p></div></section>'
details=re.sub(r'(?m)^!\[.*\]\(.*\)\s*$|^\[(?:Audio|Audio label)\]\(.*\)\s*$|^\[JOIN DROP.*\]\(.*\)\s*$|^\[Follow via RSS\]\(.*\)\s*$','',welcome)
details=details.split('## ',1)
tiles=''.join('<a class="tile" href="'+u+'.html"><h3>'+html.escape(t)+'</h3></a>' for t,u in nav)
(out/'index.html').write_text(shell(title,hero+('<article class="page">'+size_images(md('## '+details[1]))+'</article>' if len(details)>1 else '')+'<h2>Inside the album</h2><div class="tiles">'+tiles+'</div><h2>Open Web Tools</h2><nav class="tiles"><a class="tile" href="dirtree.html">DirTree</a><a class="tile" href="smart-bundle.zip" download>Download Smart Bundle</a><a class="tile" href="toolkit.html">Open Web Toolkit</a></nav>'),encoding='utf-8')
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
# Generate a public file index with relative paths and canonical URLs.
def write_indexes(root, offline=False):
    names=[f.relative_to(root).as_posix() for f in sorted(root.rglob('*')) if f.is_file() and not any(part.startswith('.') for part in f.relative_to(root).parts) and f.name not in ('dirtree.html','dirtree.md','dirtree.json','provenance.json','smart-bundle.zip')]
    if offline:
        names=[n for n in names if not n.endswith('.py') and n != 'bundle-policy.json']
    names += ['dirtree.html','dirtree.md','dirtree.json','provenance.json']
    if not offline:names.append('smart-bundle.zip')
    entries=[{'path':n,'href':quote(n,safe='/'),'url':base+quote(n,safe='/')} for n in sorted(set(names))]
    (root/'dirtree.json').write_text(json.dumps({'title':title,'files':entries},indent=2),encoding='utf-8')
    markdown='# DirTree — '+title+'\n\n'+''.join('- ['+e['path'].replace('[','\\[').replace(']','\\]')+']('+ (e['href'] if offline else e['url']) +')\n' for e in entries)
    (root/'dirtree.md').write_text(markdown,encoding='utf-8')
    links=''.join('<li><a href="'+html.escape(e['href'],quote=True)+'">'+html.escape(e['path'])+'</a></li>' for e in entries)
    (root/'dirtree.html').write_text(shell('DirTree','<article class="page"><h1>DirTree</h1><p>Open collection files directly. <a href="dirtree.md">Markdown DirTree for BonBon</a></p><ul>'+links+'</ul></article>'),encoding='utf-8')
def write_manifest(root):
    records={f.relative_to(root).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(root.rglob('*')) if f.is_file() and f.name not in ('provenance.json','smart-bundle.zip')}
    data={'note':'File integrity only; not independent rights verification. Manifest and enclosing archive excluded.','files':records}
    (root/'provenance.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
write_indexes(out)
policy=json.loads((p/'bundle-policy.json').read_text(encoding='utf-8'))
with tempfile.TemporaryDirectory() as tmp:
    offline=Path(tmp)/'bundle'
    shutil.copytree(out,offline)
    # Do not distribute recordings unless the publisher explicitly opts in.
    if not policy.get('include_audio_in_zip',False):
        for f in (offline/'music').rglob('*'):
            if f.is_file() and f.suffix.lower() not in ('.md','.txt','.html'):
                f.unlink()
        home=(offline/'index.html').read_text(encoding='utf-8')
        home=re.sub(r'<audio\b[^>]*>.*?</audio>', '<p>Audio is available on the published website when authorized.</p>',home,flags=re.S)
        (offline/'index.html').write_text(home,encoding='utf-8')
    # The extracted copy is already the bundle; no recursive ZIP link.
    home=(offline/'index.html').read_text(encoding='utf-8').replace('<a class="tile" href="smart-bundle.zip" download>Download Smart Bundle</a>','<a class="tile" href="README.html">Make It Yours</a>')
    (offline/'index.html').write_text(home,encoding='utf-8')
    for name in ('build-html.py','localize-images.py','bundle-policy.json','.gitignore'):
        shutil.copy2(p/name,offline/name)
    shutil.copytree(p/'.github',offline/'.github')
    write_indexes(offline,offline=True)
    write_manifest(offline)
    with zipfile.ZipFile(out/'smart-bundle.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(offline.rglob('*')):
            if f.is_file():z.write(f,f.relative_to(offline).as_posix())
    with zipfile.ZipFile(out/'smart-bundle.zip') as z:
        assert z.testzip() is None
        assert {'index.html','README.md','dirtree.json','dirtree.md','toolkit.md','provenance.json','build-html.py','.github/workflows/publish.yml'} <= set(z.namelist())
write_manifest(out)
shutil.copy2(out/'provenance.json',p/'provenance.json')
