# هر سه روز یک تبلیغ تازه از promo-pool.json در update.json می‌گذارد
import json,datetime,os
today=datetime.date.today()
pool=json.load(open("promo-pool.json",encoding="utf-8"))
n=dict(pool[(today.toordinal()//3)%len(pool)])
n["id"]="auto-"+today.isoformat()
n["until"]=(today+datetime.timedelta(days=7)).isoformat()
for f in ("update.json","update-af.json"):
    if not os.path.exists(f): continue
    d=json.load(open(f,encoding="utf-8"))
    d["notices"]=[n]
    with open(f,"w",encoding="utf-8") as o:
        json.dump(d,o,ensure_ascii=False,indent=1); o.write("\n")
