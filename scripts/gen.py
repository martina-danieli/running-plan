import json, html
from datetime import date, timedelta
P = {
 1: dict(name="10k speed", wk=(1,6), goal="Sharpen up for a 10k race on Sun 24 Jan. Target 57:30–58:30.",
   z=[("Easy","6:30–6:45","Most runs"),("Long run","6:40–7:00","Wednesday long runs"),("Medium","6:15","Last km of some long runs"),
      ("Hard (tempo)","6:00","Continuous tempo"),("10k pace","5:50","Race-pace reps"),("Intervals","5:40","800 m–1 km reps")]),
 2: dict(name="Half marathon", wk=(7,15), goal="Stretch the speed to 21.1 km. Half pace 5:40/km = 1:59:40. Reset these paces from your January 10k.",
   z=[("Easy","6:25–6:40","Most runs"),("Long run","6:35–6:55","Wednesday long runs"),("Medium","6:05","Last km of some long runs"),
      ("Hard (tempo)","5:50","Continuous tempo"),("Half pace","5:40","Race-pace reps"),("10k pace","5:30","Shorter reps"),("Intervals","5:20","1 km reps")]),
}
def zp(p,name): return next(z[1] for z in P[p]["z"] if z[0]==name)
def pace(p,k):
    return {"E":f"Easy {zp(p,'Easy')}","LR":f"Long {zp(p,'Long run')}","H":f"Hard {zp(p,'Hard (tempo)')}",
            "I":f"Intervals {zp(p,'Intervals')}","K":f"10k pace {zp(p,'10k pace')}",
            "P":f"Half pace {zp(p,'Half pace') if p==2 else ''}",
            "L":f"Long {zp(p,'Long run')}, then medium {zp(p,'Medium')}",
            "LP":f"Long {zp(p,'Long run')}, then half pace {zp(p,'Half pace') if p==2 else ''}",
            "R":"Race effort, even pacing"}[k]
# w: (hard, hk, hkind, long, lk, lkind, total, note)
W = {
 1:("6 × 800 m at interval pace, 400 m jog",8,"I","Long run 14 km",14,"LR",40,""),
 2:("5 × 1 km at 10k pace, 90 s jog",9,"K","Long run 16 km, last 4 km medium",16,"L",44,""),
 3:("4 × 1 km at 10k pace, 90 s jog",8,"K","Long run 13 km",13,"LR",36,"Recovery week (holidays)"),
 4:("2 × 15 min hard, 3 min jog",10,"H","Long run 17 km",17,"LR",47,""),
 5:("3 × 2 km at 10k pace, 2 min jog",10,"K","Long run 16 km, last 5 km medium",16,"L",46,""),
 7:("25 min continuous hard",9,"H","Long run 15 km",15,"LR",40,"Easy week after the race"),
 8:("3 × 3 km at half pace, 2 min jog",12,"P","Long run 17 km",17,"LR",46,""),
 9:("2 × 5 km at half pace, 3 min jog",14,"P","Long run 18 km, last 5 km at half pace",18,"LP",51,""),
 10:("5 × 1 km at interval pace, 400 m jog",9,"I","Long run 15 km",15,"LR",42,"Recovery week"),
 11:("8 km continuous at half pace",12,"P","Long run 19 km",19,"LR",50,""),
 12:("6 × 1 km at 10k pace, 90 s jog",10,"K","Long run 20 km, last 6 km at half pace",20,"LP",53,""),
 13:("10 km continuous at half pace",14,"P","Long run 21 km",21,"LR",55,"Peak week"),
 14:("3 × 2 km hard, 2 min jog",10,"H","Long run 16 km",16,"LR",44,"Taper"),
}
start=date(2026,12,14); fmt=lambda x:x.strftime("%a %-d %b")
weeks=[]
for k,p in P.items():
    for w in range(p["wk"][0],p["wk"][1]+1):
        mon=start+timedelta(weeks=w-1); d=lambda i:fmt(mon+timedelta(days=i)); E=pace(k,"E")
        if w in (6,15):
            hd=("4 × 1 km at 10k pace, kept light",8,"K") if w==6 else ("3 × 1 km at half pace",7,"P")
            race=("10k RACE (2 km warm-up first). Target 57:30–58:30",10) if w==6 else ("HALF MARATHON (1 km warm-up). Target 1:58–1:59",21)
            days=[(d(0),hd[0],hd[1],pace(k,hd[2])),(d(1),"Easy 6 km",6,E),(d(2),"Long run 10 km",10,pace(k,"LR")),
                  (d(3),"Shakeout 4 km + 4 strides",4,E),(d(4),"Rest","",""),(d(5),"Rest","",""),(d(6),race[0],race[1],"Race effort, even pacing")]
            note="Race week: race Sunday"
        else:
            hd,hk,hkind,ld,lk,lkind,tot,note=W[w]
            e=max(5,min(10,round((tot-lk-hk)/2)))
            days=[(d(0),hd,hk,pace(k,hkind)),(d(1),f"Easy {e} km, then strength",e,E),(d(2),ld,lk,pace(k,lkind)),
                  (d(3),f"Easy {e} km + 4–6 strides, then strength",e,E),(d(4),"Rest","",""),(d(5),"Rest","",""),(d(6),"Rest","","")]
        total=sum(x[2] for x in days if x[2]!="")
        weeks.append(dict(w=w,phase=k,mon=mon.isoformat(),rng=f"{mon.strftime('%-d %b')} – {(mon+timedelta(days=6)).strftime('%-d %b')}",total=total,note=note,days=days))
tldr="15 weeks, 14 Dec → 28 Mar. Your 10k is now 61:12 (6:07/km). Run Mon–Thu: hard Monday, easy Tuesday, long Wednesday, easy Thursday. 10k race Sun 24 Jan, half Sun 28 Mar."
check=[("10k race, Sun 24 Jan","57:30–58:30","On track for sub-2 on 28 Mar"),
       ("","58:30–60:00","Aim for 2:02–2:05 on 28 Mar, or move the half to April/May for sub-2"),
       ("","Slower than 60:00","Move the half to May and repeat weeks 4–6")]
rules=["Don't add more than ~10% a week; never skip a recovery week.",
       "Keep one hard day a week. If you're tired on a Monday, push it to Tuesday and swap the easy run.",
       "Sharp or one-sided pain: stop and take 2–3 days off. Hurts to walk or hop? See a physio.",
       "Missed the Wednesday long run? Do it Thursday instead of the easy run. Missed a week? Repeat it."]
# markdown
md=["# Sub-2 Half: Day-by-Day Plan\n",f"**TL;DR:** {tldr}\n"]
for k,p in P.items():
    md.append(f"## Phase {k}: {p['name']} (weeks {p['wk'][0]}–{p['wk'][1]})\n\n{p['goal']}\n\n| Effort | Pace per km | Used for |\n| --- | --- | --- |")
    md+= [f"| {a} | {b} | {c} |" for a,b,c in p["z"]]; md.append("")
    for wk in [x for x in weeks if x["phase"]==k]:
        md.append(f"### Week {wk['w']} · {wk['rng']} · {wk['total']} km"+(f" · {wk['note']}" if wk['note'] else "")+"\n\n| Day | Workout | Km | Pace /km |\n| --- | --- | --- | --- |")
        md+=[f"| {a} | {b} | {c or '—'} | {e or '—'} |" for a,b,c,e in wk["days"]]; md.append("")
md.append("## Checkpoint\n\n| 10k result | What it means |\n| --- | --- |")
md+=[f"| {b} | {c} |" for a,b,c in check]
md.append("\n## Rules\n\n"+"\n".join("- "+r for r in rules))
open("Sub-2 Half Training Plan.md","w").write("\n".join(md)+"\n")
json.dump(dict(P=P,weeks=weeks),open("data.json","w"))
print("\n".join(f"W{x['w']} {x['rng']} {x['total']}km {x['note']}" for x in weeks))
