"""CSV column extraction with resolved missing-versus-empty semantics."""
import csv
import io
import json
from random import Random


CLAUSE = ("The first CSV row is the header. Quoted fields can contain commas and doubled quotes. "
          "For rows shorter than the header, a missing field is assigned the stated restval. "
          "An explicitly empty field remains the empty string.")


def bank(split):
    rng=Random({"train":83174,"development":131831,"retention":448138,"confirmation":572143,"train-replication":705211,"seed-confirmation":326071}[split])
    rows=[]
    count={"train":320,"development":64,"retention":40,"confirmation":96,"train-replication":320,"seed-confirmation":96}[split]
    for idx in range(count):
        if split=="retention":
            seeds=rng.sample(range(12, 76),5)
            divisor=3+idx%6
            actual=sorted({n % divisor for n in seeds})
            prompt=(f"For {seeds}, take each number modulo {divisor}, deduplicate the results, "
                    "and sort them ascending. Return only the resulting JSON list or an object whose values key is that list.")
            rows.append({"question":prompt,"answer":{"values":actual},"stratum":"arithmetic-set"})
            continue
        names={"train":["device","shift","report"],"development":["parcel","warehouse","status"],
               "confirmation":["batch","bay","confirmation"],"train-replication":["route","dock","tag"],
               "seed-confirmation":["invoice","facility","dispatch"]}[split]
        target=idx%len(names)
        fill=f"missing-{rng.randrange(10,90)}"
        buf=io.StringIO()
        writer=csv.writer(buf,lineterminator="\n")
        writer.writerow(names)
        expected=[]
        hard=idx%2==1
        for pos in range(2+idx%3):
            vals=[f"{rng.choice('ABDFJKLMPRTU')}{rng.randrange(10,99)}" for _ in names]
            if hard:
                if pos==0:
                    vals[target]=vals[target]+', "archived"'
                elif pos==1:
                    vals=vals[:max(1,target)]
                else:
                    vals[target]=""
            elif pos%2:
                vals[target]=""
            writer.writerow(vals)
            expected.append(vals[target] if target<len(vals) else fill)
        actual=[r[names[target]] for r in csv.DictReader(io.StringIO(buf.getvalue()),restval=fill)]
        assert actual==expected
        mutant=list(actual)
        mutant[0]=fill if actual[0]!=fill else ""
        prompt=(f"Read this CSV with restval {fill!r}. Extract column {names[target]!r} from every data row in order. "
                "Return only the JSON list, or an object with key values containing that list.\n"+buf.getvalue())
        rows.append({"question":prompt,"answer":{"values":actual},"foil":{"values":mutant},
                     "stratum":"missing-or-quoted" if hard else "simple"})
    return rows


def with_evidence(row):
    return CLAUSE+"\n"+row["question"]


def parse(text):
    import re

    text=text.strip()
    fence=re.fullmatch(r"```(?:json)?\s*(.*?)\s*```",text,re.S)
    try:
        obj=json.loads(fence[1] if fence else text)
    except ValueError:
        return None
    if isinstance(obj,list):
        return {"values":obj}
    if isinstance(obj,dict) and set(obj)=={"values"} and isinstance(obj["values"],list):
        return obj
    return None
