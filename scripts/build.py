import json, html
D=json.load(open("data.json"))
e=html.escape
P=D["P"]; weeks=D["weeks"]
def zt(p):
    return "".join(f"<tr><td>{e(a)}</td><td class=n>{e(b)}</td><td>{e(c)}</td></tr>" for a,b,c in p["z"])
def wk(x):
    rows="".join(f"<tr{' class=race' if 'RACE' in b or 'MARATHON' in b else ''}{' class=rest' if b=='Rest' else ''}><td>{e(a)}</td><td>{e(b)}</td><td class=n>{c}</td><td>{e(f)}</td></tr>" for a,b,c,f in x["days"])
    note=f" <span class=tag>{e(x['note'])}</span>" if x["note"] else ""
    return f'<details id="w{x["w"]}" data-mon="{x["mon"]}"><summary><b>Week {x["w"]}</b> <span>{e(x["rng"])}</span> <span class=km>{x["total"]} km</span>{note}</summary><table class=stack><thead><tr><th>Day</th><th>Workout</th><th>Km</th><th>Pace /km</th></tr></thead><tbody>{rows}</tbody></table></details>'
mx=max(x["total"] for x in weeks)
bars="".join(f'<a href="#w{x["w"]}" class="bar{" r" if "Race" in x["note"] else ""}" data-mon="{x["mon"]}" title="Week {x["w"]}: {x["total"]} km"><i style="height:{x["total"]/mx*100:.0f}%"></i><s>{x["total"]}</s><u>W{x["w"]}</u></a>' for x in weeks)
phases=""
for k,p in P.items():
    ws="".join(wk(x) for x in weeks if x["phase"]==int(k))
    phases+=f'<section><h2>Phase {k}: {e(p["name"])} <small>weeks {p["wk"][0]}–{p["wk"][1]}</small></h2><p>{e(p["goal"])}</p><table class=z><thead><tr><th>Effort</th><th>Pace /km</th><th>Used for</th></tr></thead><tbody>{zt(p)}</tbody></table>{ws}</section>'
page=f'''<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Sub-2 Half Training Plan</title>
<meta name="claude:search" content="A day-by-day running plan for a 10k race and a sub-2-hour half marathon, with paces per phase. Each week opens to a table of workouts, distances and target paces, with the current week opened. A bar strip shows weekly kilometres. Also called a training schedule or running program.">
<link rel=preconnect href=https://fonts.googleapis.com><link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@700&family=Red+Hat+Text:wght@400;600&display=swap" rel=stylesheet>
<style>
:root{{color-scheme:light dark;--bg:light-dark(#f4f6fb,#070f26);--panel:light-dark(#fff,#0f1d3d);--ink:light-dark(#0b1f4b,#e8ecf7);--mute:light-dark(#55627f,#9aa6c4);--line:light-dark(#dde2ee,#22325a);--band:#0b1f4b;--acc:#e0115f;--bar:light-dark(#9fb0d6,#3b4f85)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Red Hat Text",system-ui,sans-serif;overflow-x:clip}}
h1,h2{{font-family:"Red Hat Display",system-ui,sans-serif;line-height:1.05;margin:0}}
main{{max-width:1000px;margin:auto;padding:0 16px 48px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}th,td{{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);vertical-align:top}}th{{font-weight:600;color:var(--mute);font-size:13px}}.n{{white-space:nowrap}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
@media(max-width:600px){{table{{font-size:14px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:8px;border-bottom:1px solid var(--line)}}.stack td{{display:flow-root;border:0;padding:2px 0;padding-inline-start:5.5em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:5em;margin-inline-start:-5.5em;color:var(--mute);font-size:13px}}.stack td:empty{{display:none}}}}
</style><script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script></head><body>
<style>
header{{background:var(--band);color:#fff;padding:28px 16px 22px}}header div{{max-width:1000px;margin:auto}}
header h1{{font-size:clamp(30px,6vw,46px)}}header p{{margin:10px 0 0;max-width:62ch;color:#c9d3ec}}
.strip{{display:grid;grid-template-columns:repeat(15,minmax(0,1fr));gap:4px;align-items:end;height:150px;margin-top:22px}}
.bar{{display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-decoration:none;color:#c9d3ec;font-size:12px;text-align:center}}
.bar i{{display:block;background:#3b5aa3;border-radius:3px 3px 0 0}}.bar.r i{{background:#fff}}.bar.now i{{background:var(--acc)}}.bar.now u{{color:#fff;font-weight:600}}
.bar s,.bar u{{text-decoration:none}}.bar s{{order:-1;margin-bottom:2px}}
.key{{font-size:13px;color:#c9d3ec;margin-top:6px}}.key b{{color:var(--acc)}}
</style>
<header><div><h1>Sub-2 half: 15 weeks, Mon–Thu only</h1>
<p>Your 10k is now 61:12 (6:07/km), down from 67:46 in September. Hard Monday, easy Tuesday, long Wednesday, easy Thursday. 10k race Sun 24 Jan, half marathon Sun 28 Mar.</p>
<nav class=strip>{bars}</nav><p class=key>Km per week. <b>Pink</b> is this week, white are race weeks. Tap a bar to jump to it.</p></div></header>
<style>
section{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:20px 16px;margin-top:20px}}
h2{{font-size:clamp(22px,4vw,28px)}}h2 small{{font:600 14px "Red Hat Text",system-ui,sans-serif;color:var(--mute);margin-left:6px}}
section>p{{margin:8px 0 14px;color:var(--mute)}}.z{{margin-bottom:16px}}.z td:first-child{{font-weight:600}}
details{{border-top:1px solid var(--line)}}summary{{cursor:pointer;padding:12px 4px;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline;min-height:44px}}
summary span{{color:var(--mute)}}summary .km{{font-weight:600;color:var(--ink)}}.tag{{font-size:13px;background:var(--bg);border-radius:20px;padding:1px 10px}}
details.now{{border-left:4px solid var(--acc);padding-left:8px}}details.now summary b::after{{content:" · this week";color:var(--acc)}}
tr.rest td{{color:var(--mute)}}tr.race td{{font-weight:600;color:var(--acc)}}
details table{{margin:0 0 14px}}summary:focus-visible{{outline:2px solid var(--acc)}}
</style>
<main>{phases}
<section><h2>Checkpoint: the 24 Jan 10k</h2><p>This race decides whether 28 Mar is a sub-2 day.</p>
<table class=stack><thead><tr><th>10k result</th><th>What it means</th></tr></thead><tbody>
<tr><td class=n>57:30–58:30</td><td>On track for sub-2 on 28 Mar</td></tr>
<tr><td class=n>58:30–60:00</td><td>Aim for 2:02–2:05 on 28 Mar, or move the half to April/May for sub-2</td></tr>
<tr><td class=n>Slower than 60:00</td><td>Move the half to May and repeat weeks 4–6</td></tr></tbody></table></section>
<section><h2>Rules</h2><ul>
<li>Don't add more than ~10% a week; never skip a recovery week.</li>
<li>Keep one hard day a week. Tired on Monday? Swap it with Tuesday's easy run.</li>
<li>Sharp or one-sided pain: stop and take 2–3 days off. Hurts to walk or hop? See a physio.</li>
<li>Missed the Wednesday long run? Do it Thursday instead of the easy run. Missed a week? Repeat it.</li></ul></section>
</main>
<script>{{
const t=new Date(),today=new Date(t.getFullYear(),t.getMonth(),t.getDate());
const inWeek=m=>{{const[y,mo,d]=m.split('-').map(Number);const s=new Date(y,mo-1,d),e=new Date(y,mo-1,d+7);return today>=s&&today<e}};
let cur=null;for(const d of document.querySelectorAll('details'))if(inWeek(d.dataset.mon)){{d.open=true;d.classList.add('now');cur=d}}
for(const b of document.querySelectorAll('.bar'))if(inWeek(b.dataset.mon))b.classList.add('now');
if(!cur){{const f=document.querySelector('details');if(f)f.open=true}}
}}</script></body></html>'''
open("index.html","w").write(page)
print(len(page))
