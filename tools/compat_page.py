#!/usr/bin/env python3
"""Builds the compatibility page (site/index.html) from dist/archimedes-games.json.

One self-contained page: how many games play, start or have problems in
Archimedes' Box, how many have their controls confirmed, and a searchable
list. Run after tools/build.py; the Pages workflow does both on every push.
"""
import json, os, sys, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'dist', 'archimedes-games.json')
OUT = os.path.join(ROOT, 'site', 'index.html')

KINDS = {'game': 'Game', 'game-demo': 'Playable demo'}


def run_state(g):
    w = g.get('works')
    return w if w in ('plays', 'starts', 'problems') else 'untested'


def pad_state(g):
    s = g.get('status')
    if s == 'tested':
        return 'confirmed'
    if s in ('from-manual', 'from-reference'):
        return 'worked'
    return 'unchecked'


def main():
    db = json.load(open(SRC, encoding='utf-8'))
    rows = []
    for g in db['games']:
        if g.get('category') not in KINDS:
            continue
        note = g.get('notes', '')
        rows.append({
            't': g.get('title', g['id']),
            'y': g.get('year') or '',
            'p': g.get('publisher') or '',
            'k': KINDS[g['category']],
            'r': run_state(g),
            'c': pad_state(g),
            'n': note[:600],
            'g': ','.join(g.get('genre') or []),
        })
    rows.sort(key=lambda r: r['t'].lower())
    when = datetime.datetime.now(datetime.timezone.utc).strftime('%d %B %Y')
    page = TEMPLATE.replace('@DATA@', json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
    page = page.replace('@WHEN@', html.escape(when))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(page)
    print('Wrote %s: %d games' % (os.path.relpath(OUT, ROOT), len(rows)))


TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Archimedes' Box: game compatibility</title>
<meta name="claude:search" content="A compatibility list for an Acorn Archimedes emulator. It shows how many games play, start or have problems, and how many controller layouts are confirmed, as bars and counts in a RISC OS desktop window style, with a searchable, sortable table of every game and its notes.">
<meta name="color-scheme" content="light">
<style>
:root{--desk:#777;--win:#ddd;--title:#3a5ac0;--titlet:#fff;--sunk:#bbb;--ink:#000;
--plays:#1f9d3a;--starts:#e0a800;--problems:#c62828;--untested:#9e9e9e;--worked:#e0a800;--confirmed:#1f9d3a;--unchecked:#9e9e9e}
*{box-sizing:border-box}
body{margin:0;background:var(--desk) repeating-linear-gradient(45deg,#7a7a7a 0 2px,#747474 2px 4px);
font:15px/1.4 "Homerton","Helvetica Neue",Arial,sans-serif;color:var(--ink);padding:24px 12px}
.win{max-width:1100px;margin:0 auto 22px;background:var(--win);border:2px solid #000;box-shadow:6px 6px 0 rgba(0,0,0,.35)}
.bar{background:var(--title);color:var(--titlet);font-weight:bold;padding:4px 10px;border-bottom:2px solid #000;display:flex;justify-content:space-between}
.body{padding:16px 18px}
h1{font-size:26px;margin:0 0 4px} .sub{margin:0;color:#333}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:760px){.panels{grid-template-columns:1fr}}
.panel{background:#eee;border:2px solid;border-color:#888 #fff #fff #888;padding:14px}
.panel h2{margin:0 0 2px;font-size:18px} .big{font-size:38px;font-weight:bold;line-height:1.1}
.big small{font-size:16px;font-weight:normal;color:#333}
.stack{display:flex;height:30px;border:2px solid #000;margin:12px 0 10px;background:#fff}
.stack div{height:100%;transition:filter .15s} .stack div:hover{filter:brightness(1.15)}
.legend{display:grid;grid-template-columns:auto 1fr auto auto;gap:4px 10px;align-items:center}
.sw{width:14px;height:14px;border:1px solid #000} .num{text-align:right;font-weight:bold}.pc{text-align:right;color:#333;min-width:48px}
.legend a{color:inherit;text-decoration:none;cursor:pointer}.legend a:hover{text-decoration:underline}
.tools{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.tools input,.tools select{font:inherit;padding:5px 8px;border:2px solid;border-color:#888 #fff #fff #888;background:#fff}
.tools input{flex:1;min-width:200px}
table{width:100%;border-collapse:collapse;background:#fff;border:2px solid #000}
th{background:#ccc;text-align:left;padding:5px 8px;border-bottom:2px solid #000;position:sticky;top:0;cursor:pointer;user-select:none}
td{padding:4px 8px;border-bottom:1px solid #ddd;vertical-align:top} tr.g:hover td{background:#eef}
tr.g{cursor:pointer} tr.n td{background:#f6f6f0;font-size:13px;color:#222}
.tag{display:inline-block;padding:1px 8px;border:1px solid #000;font-size:12px;font-weight:bold;color:#fff;white-space:nowrap}
.tag.untested,.tag.unchecked{color:#000}
.plays,.confirmed{background:var(--plays)}.starts,.worked{background:var(--starts)}.problems{background:var(--problems)}.untested,.unchecked{background:var(--untested)}
.foot{font-size:13px;color:#222} .foot a{color:#1a3aa0}
.count{margin:6px 0;font-size:13px;color:#333}
</style>
</head>
<body>
<div class="win"><div class="bar"><span>Archimedes' Box</span><span>Compatibility</span></div><div class="body">
<h1>Game compatibility</h1>
<p class="sub">How the Acorn Archimedes games in the <a href="https://github.com/SimplyAustinYT/archimedes-gamedb">games database</a> run in <a href="https://github.com/SimplyAustinYT/ArchimedesBox">Archimedes' Box</a>, and whether their controller layouts have been checked. Updated @WHEN@, every time the database changes.</p>
</div></div>

<div class="win"><div class="bar"><span>Summary</span><span id="total"></span></div><div class="body panels">
<div class="panel" id="p-run"></div>
<div class="panel" id="p-pad"></div>
</div></div>

<div class="win"><div class="bar"><span>Every game</span><span id="shown"></span></div><div class="body">
<div class="tools">
<input id="q" type="search" placeholder="Search titles, publishers, years...">
<select id="fr"><option value="">Any state</option><option value="plays">Plays</option><option value="starts">Starts, not played yet</option><option value="problems">Problems</option><option value="untested">Not tested yet</option></select>
<select id="fc"><option value="">Any controls</option><option value="confirmed">Controls confirmed</option><option value="worked">Controls worked out</option><option value="unchecked">Controls not checked</option></select>
<select id="fg"><option value="">Any genre</option><option value="action">Action</option><option value="adventure">Adventure</option><option value="arcade-adventure">Arcade adventure</option><option value="board-game">Board game</option><option value="breakout">Bat and ball</option><option value="beat-em-up">Beat &#39;em up</option><option value="card-game">Card game</option><option value="casino">Casino</option><option value="flight-sim">Flight sim</option><option value="maze">Maze</option><option value="pinball">Pinball</option><option value="platform">Platform</option><option value="puzzle">Puzzle</option><option value="quiz">Quiz</option><option value="racing">Racing</option><option value="rpg">Role-playing</option><option value="shoot-em-up">Shoot &#39;em up</option><option value="simulation">Simulation</option><option value="sports">Sports</option><option value="strategy">Strategy</option><option value="text-adventure">Text adventure</option><option value="word-game">Word game</option></select>
<select id="fk"><option value="">Games and demos</option><option value="Game">Games</option><option value="Playable demo">Playable demos</option></select>
</div>
<table><thead><tr><th data-s="t">Title</th><th data-s="y">Year</th><th data-s="p">Publisher</th><th data-s="r">Runs</th><th data-s="c">Controls</th></tr></thead><tbody id="tb"></tbody></table>
<p class="count">Click a game to read its notes.</p>
</div></div>

<div class="win"><div class="bar"><span>What the states mean</span><span></span></div><div class="body foot">
<p><b>Plays</b>: played in Archimedes' Box with its controller layout. <b>Starts</b>: it starts by itself and reaches its title or game screen, but hasn't been played yet, so it may well play fine. <b>Problems</b>: it stops, or needs something it can't have here (the notes say what). <b>Not tested yet</b>: in the database, not booted yet.</p>
<p><b>Controls confirmed</b>: the layout was tried in the game. <b>Worked out</b>: taken from the game's manual, its help file or its own code, not tried yet. <b>Not checked</b>: the standard layout is used until someone checks.</p>
<p>Something wrong, or a game you've tested? <a href="https://github.com/SimplyAustinYT/archimedes-gamedb#helping-out">Help out</a>. Archimedes' Box is made by Simply Austin: <a href="https://www.youtube.com/@SimplyAustins?sub_confirmation=1">YouTube</a>.</p>
</div></div>

<script>
const D=@DATA@;
const RUN=[['plays','Plays'],['starts','Starts, not played yet'],['problems','Problems'],['untested','Not tested yet']];
const PAD=[['confirmed','Confirmed'],['worked','Worked out'],['unchecked','Not checked']];
const LR=Object.fromEntries(RUN),LP=Object.fromEntries(PAD);
function panel(el,title,key,list,lead){
  const n=D.length,c={};D.forEach(r=>c[r[key]]=(c[r[key]]||0)+1);
  const pct=v=>(100*(c[v]||0)/n);
  let h=`<h2>${title}</h2><div class="big">${(c[lead]||0).toLocaleString()} <small>of ${n.toLocaleString()} ${lead=='plays'?'play':'confirmed'} (${pct(lead).toFixed(1)}%)</small></div><div class="stack">`;
  list.forEach(([v,l])=>{if(c[v])h+=`<div class="${v}" style="width:${pct(v)}%" title="${l}: ${c[v]}"></div>`});
  h+='</div><div class="legend">';
  list.forEach(([v,l])=>{h+=`<span class="sw ${v}"></span><a data-f="${key}" data-v="${v}">${l}</a><span class="num">${(c[v]||0).toLocaleString()}</span><span class="pc">${pct(v).toFixed(1)}%</span>`});
  el.innerHTML=h+'</div>';
}
panel(document.getElementById('p-run'),'Does it run?','r',RUN,'plays');
panel(document.getElementById('p-pad'),'Controller layout','c',PAD,'confirmed');
document.getElementById('total').textContent=D.length.toLocaleString()+' games and demos';
const q=document.getElementById('q'),fr=document.getElementById('fr'),fc=document.getElementById('fc'),fk=document.getElementById('fk'),fg=document.getElementById('fg'),tb=document.getElementById('tb');
let sk='t',sd=1;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function draw(){
  const t=q.value.trim().toLowerCase();
  let rows=D.filter(r=>(!fr.value||r.r==fr.value)&&(!fc.value||r.c==fc.value)&&(!fk.value||r.k==fk.value)&&(!fg.value||(','+r.g+',').includes(','+fg.value+','))&&(!t||(r.t+' '+r.p+' '+r.y).toLowerCase().includes(t)));
  rows.sort((a,b)=>(String(a[sk]).localeCompare(String(b[sk]),undefined,{numeric:true}))*sd);
  tb.innerHTML=rows.map((r,i)=>`<tr class="g" data-i="${D.indexOf(r)}"><td>${esc(r.t)}${r.k!='Game'?' <small>(demo)</small>':''}</td><td>${esc(r.y)}</td><td>${esc(r.p)}</td><td><span class="tag ${r.r}">${LR[r.r]}</span></td><td><span class="tag ${r.c}">${LP[r.c]}</span></td></tr>`).join('');
  document.getElementById('shown').textContent=rows.length.toLocaleString()+' shown';
}
tb.addEventListener('click',e=>{const tr=e.target.closest('tr.g');if(!tr)return;
  const nx=tr.nextElementSibling;if(nx&&nx.classList.contains('n')){nx.remove();return}
  const r=D[tr.dataset.i];tr.insertAdjacentHTML('afterend',`<tr class="n"><td colspan="5">${esc(r.n||'No notes yet.')}</td></tr>`)});
document.querySelectorAll('th').forEach(th=>th.onclick=()=>{sd=sk==th.dataset.s?-sd:1;sk=th.dataset.s;draw()});
document.querySelectorAll('.legend a').forEach(a=>a.onclick=()=>{(a.dataset.f=='r'?fr:fc).value=a.dataset.v;draw();tb.closest('.win').scrollIntoView({behavior:'smooth'})});
[q,fr,fc,fk,fg].forEach(el=>el.addEventListener('input',draw));
draw();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    main()
