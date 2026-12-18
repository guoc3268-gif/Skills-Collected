"""Render a six-or-fewer-stage guide from trusted local Markdown and JSON."""
import sys,json,re,html
from pathlib import Path
src=Path(sys.argv[1])
cfg=json.load(sys.stdin)
esc=html.escape
def inline(s):
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',esc(s))
    return re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1 ↗</a>',s)
def render(s):
    out=[];table=False
    for line in s.splitlines()+['']:
        t=inline(line.strip())
        if t.startswith('|'):
            if re.match(r'^\|[\s:|-]+$',t):continue
            cells=t.strip('|').split('|')
            if not table:out.append('<table>');headers=cells
            tag='td' if table else 'th'
            out.append('<tr>'+''.join(f'<{tag} data-label="{esc(h)}">{c}</{tag}>' for h,c in zip(headers,cells))+'</tr>')
            table=True;continue
        if table:out.append('</table>');table=False
        if not t or line in cfg.get("mapped_lines",[]):continue
        if t.startswith('- [ ] '):out.append('<label><input type="checkbox"><span>'+t[6:]+'</span></label>')
        elif t.startswith('- '):out.append('<p class="bullet">'+t[2:]+'</p>')
        elif t.startswith('&gt; '):out.append('<blockquote>'+t[5:]+'</blockquote>')
        elif t.startswith('## '):out.append('<h3>'+t[3:]+'</h3>')
        else:out.append('<p>'+t+'</p>')
    return ''.join(out)
raw=src.read_text().split('\n',1)[1]
parts=re.split(cfg['split'],raw,flags=re.M)
assert len(parts)==1+2*len(cfg['nodes'])
icons=[
'M4 5h16v15H4z M8 3v4m8-4v4M4 10h16M8 15l2 2 5-5',
'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0M15 15l6 6M7 10h6',
'M5 3h10l4 4v14H5zM14 3v6h5M9 13h6M9 17h4',
'M3 10l9-7 9 7M5 9v12h14V9M10 21v-7h4v7',
'M3 4h18v13H9l-5 4v-4H3zM7 9h10M7 13h6',
'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M8 12l3 3 6-6',
'M8 6l-6 6 6 6M16 6l6 6-6 6M14 3l-4 18',
'M3 4h18v13H3zM8 21h8M12 17v4M3 13h18',
'M3 20h18M5 16v-4M11 16V8M17 16V4']
road=nav=body=''
for i,(name,hint,icon) in enumerate(cfg['nodes'],1):
    title,content=parts[2*i-1:2*i+1]
    active='origin' if i==cfg['focus'] else ''
    road+=f'<a class="{active}" href="#s{i}"><i><svg viewBox="0 0 24 24"><path d="{icons[icon]}"/></svg></i><b>0{i}　{esc(name)}</b><small>{esc(hint)}</small></a>'
    nav+=f'<a href="#s{i}">0{i}　{esc(name)}</a>'
    body+=f'<section id="s{i}"><h2><em>0{i}</em>{esc(re.sub(cfg["strip"],"",title))}</h2>{render(content)}</section>'
style="""
*{box-sizing:border-box}body{margin:0;background:#f6f7f9;color:#1c293b;font:16px/1.85 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif}main{max-width:1160px;margin:auto;padding:0 4% 60px}header,.line{display:flex;align-items:center;justify-content:space-between}header{padding:23px 0;border-bottom:1px solid #dce1e8;font-size:14px;font-weight:600}header b:before{content:'◈';color:var(--a);margin-right:9px;font-size:21px}button{cursor:pointer;font:inherit;color:#42546c;background:white;padding:5px 14px;border:1px solid #d8dfe6;border-radius:24px}h1{font-size:clamp(32px,4.5vw,54px);letter-spacing:-.04em;line-height:1.25;margin:12px 0}h1 span{color:var(--a)}@media(min-width:801px){h1 span:before{content:" · "}}.kicker,em{font:600 13px ui-monospace,monospace;letter-spacing:2px;color:var(--a)}.kicker{margin-top:38px}.lead{font-size:18px;color:#46566c;margin:0 0 26px}.map,article{background:white;border:1px solid #e0e5ec;border-radius:20px;padding:26px 32px}.line small,small{color:#566579;font-size:14px}.road{display:flex;margin:24px 0;gap:0}.road a{flex:1;display:grid;justify-items:center;position:relative;text-decoration:none;color:inherit}.road a:not(:last-child):after{content:"";position:absolute;width:calc(100% - 62px);height:8px;top:22px;left:calc(50% + 31px);background:#a7b5c6;clip-path:polygon(0 42%,90% 42%,90% 0,100% 50%,90% 100%,90% 58%,0 58%)}i{display:grid;place-items:center;border-radius:50%;width:52px;height:52px;background:#eff2f6;color:#4e617c;margin-bottom:10px}svg{width:25px;fill:none;stroke:currentColor;stroke-width:1.65;stroke-linejoin:round;stroke-linecap:round}.origin i,.road a:hover i,.road a:focus i{background:var(--a);color:white}.origin b,.origin small,a{color:var(--a)}.note,blockquote{margin:0;padding:15px 20px;border-radius:10px;background:var(--p);color:#21334a}.note b{color:var(--a);margin-right:14px}.grid{display:grid;grid-template-columns:185px 1fr;gap:30px;margin-top:28px}nav{position:sticky;top:20px;align-self:start}nav a{display:block;text-decoration:none;color:#526177;padding:7px 12px;border-radius:8px;font-size:15px}nav a:hover,nav a.on{color:var(--a);background:var(--p);font-weight:600}article{min-width:0;padding:22px 36px}section{border-top:1px solid #dde4ec;margin-top:30px;padding-top:10px;scroll-margin-top:18px}section:target h2{color:var(--a)}h2{font-size:23px;line-height:1.5}em{margin-right:14px}h3{font-size:19px}p,label,td{color:#344359}strong{color:#142339}label{display:flex;gap:12px;padding:13px 0;cursor:pointer;border-top:1px dashed #dce3ec}input{flex:none;width:18px;height:18px;margin:6px 0;accent-color:var(--a)}input:checked+span{color:#526b62;background:#eef8f3}.bullet{padding-left:18px;border-left:3px solid var(--a)}table{border-collapse:collapse;font-size:15px}th,td{padding:12px;text-align:left;vertical-align:top;border-bottom:1px solid #dde4ec}th{background:var(--p)}td:first-child{width:24%;font-weight:600}#up{position:fixed;bottom:18px;right:14px;font-size:14px;text-decoration:none;background:#21334a;color:white;border-radius:20px;padding:6px 14px}progress{width:100%;accent-color:var(--a)}#count{padding:15px 10px;font-size:14px}
@media(max-width:800px){h1 span{display:block;font-size:26px;margin-top:6px}h1 span:before{content:none}#up{position:static;display:block;width:max-content;margin:0 auto 24px}.grid{display:block}nav a{display:none}nav{position:static}.map,article{padding:18px}.grid{margin-top:6px}.road{display:grid;gap:10px;margin:16px 0}.road a{grid-template-columns:37px 1fr auto;align-items:center;justify-items:start;gap:10px}.road a:not(:last-child):after{height:10px;width:2px;top:36px;left:17px;clip-path:none}i{width:36px;height:36px;margin:0}svg{width:19px}.lead{font-size:16px}.kicker{margin-top:24px}.line small{font-size:12px}h2{font-size:20px}table,tr,td{display:block}tr:first-child{display:none}td:first-child{width:100%;background:var(--p)}td:not(:first-child):before{content:attr(data-label);display:block;color:var(--a);font-weight:bold}.note{padding:12px}.road b{font-size:15px}.road small{font-size:13px}}
@media print{nav,button,#up{display:none}.grid{display:block}body{background:white}article{border:none;padding:0}h2,h3{break-after:avoid}label,tr{break-inside:avoid}}
"""
js="""
const boxes=[...document.querySelectorAll('input')],count=document.querySelector('#count');
function refresh(){let n=boxes.filter(x=>x.checked).length;count.innerHTML=boxes.length?'已核对 '+n+' / '+boxes.length+'<progress aria-label="核对进度" value="'+n+'" max="'+boxes.length+'"></progress>':''}
boxes.forEach(x=>x.onchange=refresh);refresh();
function locate(){document.querySelectorAll('nav a').forEach(x=>x.classList.toggle('on',x.hash===location.hash))}
onhashchange=locate;locate();
"""
title,accent,lead,note=map(esc,cfg['copy'])
page=f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · 知识地图</title><style>:root{{--a:{cfg['color']};--p:{cfg['tint']}}}{style}</style><body id="top"><main><header><b>知识地图　/　{title}</b><button onclick="print()">打印 / PDF</button></header><div class="kicker">FIELD GUIDE　 /　 {len(cfg['nodes']):02} 个阶段</div><h1>{title}<span>{accent}</span></h1><p class="lead">{lead}</p><div class="map"><div class="line"><b>全程路线</b><small>点击节点查看细节 ↓</small></div><div class="road">{road}</div><div class="note"><b>从你提到的词出发</b>{note}</div></div><div class="grid"><nav><a href="#top">↑　全程路线</a>{nav}<div id="count"></div></nav><article>{render(parts[0])}{body}</article></div></main><a id="up" href="#top">↑ 总览</a><script>{js}</script></body></html>'''
src.with_suffix('.html').write_text(page)
