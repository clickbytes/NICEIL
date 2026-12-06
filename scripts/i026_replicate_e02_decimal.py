"""Independent Decimal implementation for preregistered I026."""
import hashlib
import json
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 40
SOURCE = Path("external/reference_data/normalized/ame2026.jsonl")
V, S, C, A, P = map(Decimal, ("15.75", "17.8", "0.711", "23.7", "12"))
H, NUC = Decimal("7.28897108"), Decimal("8.07131807")


def block(z):
    h = hashlib.sha256(("NICEIL-E02-v1|" + str(z)).encode()).hexdigest()
    k = int(h, 16) % 10
    return "train" if k < 6 else "validation" if k < 8 else "test"


def semf(z, n):
    z, n = Decimal(z), Decimal(n)
    a = z + n
    if not z % 2 and not n % 2:
        pairing = P / a.sqrt()
    elif z % 2 and n % 2:
        pairing = -P / a.sqrt()
    else:
        pairing = Decimal(0)
    return V*a - S*(a ** (Decimal(2)/Decimal(3))) - C*z*(z-1)/(a ** (Decimal(1)/Decimal(3))) - A*(n-z)**2/a + pairing


def metrics(records, field):
    e = sorted([r[field] - r["target"] for r in records], key=abs)
    count = len(e)
    return {"n": count, "MAE_MeV": sum(map(abs,e))/count,
            "RMSE_MeV": (sum(x*x for x in e)/count).sqrt(),
            "mean_signed_error_MeV": sum(e)/count,
            "median_absolute_error_MeV": (abs(e[(count-1)//2])+abs(e[count//2]))/2,
            "p90_absolute_error_MeV": abs(e[(9*count+9)//10-1])}


def main():
    data=[]
    for line in SOURCE.open():
        row=json.loads(line)
        z,n=row["Z"],row["N"]
        if z<2 or n<2 or row["mass_excess_keV"]["status"]!="numeric" or row["mass_excess_source_status"]!="unmarked_evaluated":
            continue
        data.append({"split":block(z),"target":Decimal(str(row["mass_excess_keV"]["value"]))/1000,
                     "pred":Decimal(z)*H+Decimal(n)*NUC-semf(z,n),"unc":row["mass_excess_unc_keV"]["value"]})
    train=[r for r in data if r["split"]=="train"]
    avg=sum(r["target"] for r in train)/len(train)
    for r in data:r["mean"]=avg
    result={"n_total":len(data),"split_counts":{},"primary":{},"constant_baseline":{}}
    for name in ("train","validation","test"):
        part=[r for r in data if r["split"]==name]
        result["split_counts"][name]=len(part)
        result["primary"][name]=metrics(part,"pred")
        result["constant_baseline"][name]=metrics(part,"mean")
    print(json.dumps(result,default=str,indent=2,sort_keys=True))


if __name__=="__main__":main()
