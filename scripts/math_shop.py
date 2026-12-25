"""Local arithmetic only. Costs must use consistent bases. Python 3.9+."""
import argparse
from decimal import Decimal as D, InvalidOperation, ROUND_HALF_UP
import json

def number(x):
    try:
        n = D(x)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("invalid decimal")
    if not n.is_finite() or n < 0 or n > D("1e15"):
        raise argparse.ArgumentTypeError("expected a finite non-negative value")
    return n

def positive(x):
    n = number(x)
    if not n:
        raise argparse.ArgumentTypeError("must be positive")
    return n

def count(x):
    n = number(x)
    if n != int(n):
        raise argparse.ArgumentTypeError("expected an integer")
    return n

def money(x):
    return None if x is None else str(x.quantize(D("0.0001"), rounding=ROUND_HALF_UP))

def div(a,b):
    return a/b if b else None

def output(**items):
    print(json.dumps({k:money(v) if isinstance(v,D) else v for k,v in items.items()},ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    f = sub.add_parser("freight")
    f.add_argument("--cm", nargs=3, required=True, type=positive, metavar=("L","W","H"))
    for key in ("kg","divisor","fx"):
        f.add_argument("--"+key, required=True, type=positive)
    f.add_argument("--qty", required=True, type=count)
    for key in ("cny-kg","cny-item","cny-extra"):
        f.add_argument("--"+key, required=True, type=number)
    u = sub.add_parser("unit")
    u.add_argument("--price",type=positive,required=True)
    for key in ("landed","last","handling","fee","commission","loss","other"):
        u.add_argument("--"+key, type=number, required=True)
    u.add_argument("--cpa",type=number)
    u.add_argument("--keep",type=number,default=D(0))
    b = sub.add_parser("budget")
    for key in ("gmv","roas","factor","cap"):
        b.add_argument("--"+key,type=positive,required=True)
    a = sub.add_parser("funnel")
    for key in ("impressions","clicks","orders"):
        a.add_argument("--"+key,type=count,required=True)
    for key in ("sales","spend"):
        a.add_argument("--"+key,type=number,required=True)
    x = parser.parse_args()
    if x.op=="freight":
        if not x.qty:
            parser.error("qty must be positive")
        l,w,h=x.cm
        dim=l*w*h/x.divisor
        charge=max(x.kg,dim)
        cost=charge*x.cny_kg+x.cny_extra
        output(dim_kg=dim,charge_kg=charge,box_cny=cost,first_cny=cost/x.qty,
               landed_usd=(x.cny_item+cost/x.qty)/x.fx)
    elif x.op=="unit":
        cost=x.landed+x.last+x.handling+x.fee+x.commission+x.loss+x.other
        margin=x.price-cost
        room=margin-x.keep
        output(cost_usd=cost,pre_ad_usd=margin,pre_ad_pct=100*margin/x.price,
               break_even_roas=x.price/margin if margin>0 else None,
               max_cpa_usd=room if room>0 else None,
               min_roas_to_keep=x.price/room if room>0 else None,
               post_ad_usd=margin-x.cpa if x.cpa is not None else None,
               positive_ad_room=room>0)
    elif x.op=="budget":
        if x.factor<1:
            parser.error("headroom factor must be >= 1")
        base=x.gmv/x.roas
        output(base=base,with_headroom=base*x.factor,capped=min(base*x.factor,x.cap),
               cap_below_base=x.cap<base,gmv_at_cap_and_target=x.cap*x.roas)
    else:
        output(ctr_pct=div(100*x.clicks,x.impressions),orders_per_100_clicks=div(100*x.orders,x.clicks),
               cpa=div(x.spend,x.orders),roas=div(x.sales,x.spend),aov=div(x.sales,x.orders),
               check_scope=x.clicks>x.impressions or x.orders>x.clicks or bool(x.sales and not x.orders))

if __name__=="__main__":
    main()
