"""Read one day's card or summarize same-window organic posts. No network or writes."""
import argparse
import csv
import datetime
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "账号 日期 作品 分组 窗口小时 来源 状态 播放 目标反应 商品点击".split()
TRAD = str.maketrans("帳號賬組時來狀態標應點擊審公開隱費備註", "账号账组时来状态标应点击审公开隐费备注")
STATES = {"正常", "审核中", "不公开", "作品受限", "账号受限", "待查"}
SOURCES = {"自然", "付费", "混合", "未知"}

def normalize(s):
    return s.strip().translate(TRAD)

def day(n):
    raw = (ROOT/"references"/"launch.md").read_text(encoding="utf-8")
    head, *cards = re.split(r"(?m)(?=^## D\d+ )", raw)
    print("实操建议，非平台门槛。已有异常先查 issues.md。")
    print(head.split("## 每天共用",1)[1].strip())
    print(next(c.strip() for c in cards if c.startswith(f"## D{n} ")))

def value(s, field):
    if not s:
        return None
    if not re.fullmatch(r"\d+", s):
        raise ValueError(f"{field}必须为非负整数或留空")
    return int(s)

def parse(row):
    if not all(row[x] for x in FIELDS[:4]):
        raise ValueError("账号、日期、作品、分组必填")
    date = datetime.date.fromisoformat(row["日期"])
    src, state = normalize(row["来源"]), normalize(row["状态"])
    if src not in SOURCES or state not in STATES:
        raise ValueError("来源或状态不在 screen.md 列表中")
    hours, views, intent, clicks = [value(row[x],x) for x in ("窗口小时","播放","目标反应","商品点击")]
    if views == 0 and (intent or clicks):
        raise ValueError("零播放却有反应或点击，请核对窗口与来源")
    return date,src,state,hours,views,intent,clicks

def check(path, hours):
    groups = defaultdict(list)
    seen = set()
    blocked = set()
    with path.open(encoding="utf-8-sig",newline="") as f:
        records = csv.reader(f,strict=True)
        names = [normalize(x) for x in next(records,[])]
        if not set(FIELDS).issubset(names) or len(names)!=len(set(names)):
            raise ValueError("表头缺列或重复，请使用 assets/account-log.csv")
        for values in records:
            if not any(x.strip() for x in values):
                continue
            try:
                if len(values)!=len(names):
                    raise ValueError("列数与表头不符")
                row=dict(zip(names,(v.strip() for v in values)))
                a,clip,group = row["账号"],row["作品"],row["分组"]
                if (a,clip) in seen:
                    raise ValueError("同账号作品代号重复，请更新原行")
                seen.add((a,clip))
                record=parse(row)
                if record[2]=="账号受限":
                    blocked.add(a)
                groups[a,group].append(record)
            except ValueError as e:
                raise ValueError(f"第 {records.line_num} 行：{e}") from e
    if not groups:
        raise ValueError("没有作品记录，不能判定")
    for (a,group),records in sorted(groups.items()):
        samples={}
        omitted=Counter()
        # Stable sort preserves publication order supplied for the same day.
        for date,src,state,h,views,intent,clicks in sorted(records,key=lambda r:r[0]):
            if state!="正常": omitted[state]+=1
            elif src!="自然": omitted[src]+=1
            elif h!=hours: omitted["异窗或缺窗口"]+=1
            elif views is None: omitted["缺播放"]+=1
            elif date in samples: omitted["同日额外"]+=1
            else: samples[date]=(views,intent,clicks)
        recent=sorted(samples)[-3:]
        data=[samples[d] for d in recent]
        v=[p[0] for p in data]
        active=sum(n>0 for n in v)
        reactions=sum(bool(p[1]) for p in data)
        missing=sum(p[1] is None for p in data)
        if a in blocked:
            result="账号受限记录，先核解除状态，暂停受影响操作"
        elif len(v)==3 and active==0:
            result="全零，先排查"
        elif v[-2:]==[0,0]:
            result="连续零播，先排查"
        elif len(v)<3:
            result="补样或等满窗"
        elif active<3:
            result="间断破零，查零播并重测"
        elif reactions>=2:
            result="主测候选，复核样本量、受众与历史趋势"
        elif missing:
            result="反应记录不全，补核意向"
        else:
            result="已反复破零，重验有效角度" if reactions else "已反复破零，改问题再测"
        notes=[f"{a} / {group}",result,f"{hours}h 自然 {len(v)}天"]
        if v:
            notes+=["播放 "+"/".join(map(str,v)),f"中位 {statistics.median(v):g}",
                    f"目标反应 {reactions}天，未知 {missing}天",f"截至 {recent[-1]}"]
            if sum(v) and all(p[2] is not None for p in data):
                clicks=sum(p[2] for p in data)
                notes.append(f"每百播放点击 {100*clicks/sum(v):.2f} ({clicks}/{sum(v)})")
        if omitted:
            notes.append("未纳入 "+", ".join(f"{k}×{n}" for k,n in omitted.items()))
        print(" | ".join(notes))
    print("仅作初筛。另核最新通知、日期、受众和商业资格，不能证明成交或账号权重。")

def main():
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="task",required=True)
    sub.add_parser("day").add_argument("n",type=int,choices=range(1,15))
    cmd=sub.add_parser("check")
    cmd.add_argument("csv",type=Path)
    cmd.add_argument("--hours",type=int,default=24)
    args=parser.parse_args()
    try:
        if args.task=="day":
            day(args.n)
        else:
            if args.hours<=0:
                raise ValueError("窗口小时必须为正整数")
            check(args.csv,args.hours)
    except (csv.Error,OSError,ValueError) as err:
        parser.error(str(err))

if __name__=="__main__":
    main()
