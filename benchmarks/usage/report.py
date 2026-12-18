"""Summarize valid ChatGPT allowance batches and API requests without inventing missing metrics."""
import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path
from score import score

def batch_delta(row, window):
    if row["reset_or_overlap"].strip().lower() not in ("no","false","0"):
        return None
    n=int(row["count"])
    a=float(row[f"usage_{window}_before_pct"])
    b=float(row[f"usage_{window}_after_pct"])
    if n<1 or not 0<=a<=b<=100:
        return None
    return (b-a,n)

def summarize(batches,api,runs=()):
    groups=defaultdict(list)
    for r in batches:
        groups[("chatgpt",r["config"],r["task"],r["cache_condition"])].append(r)
    for r in api:
        groups[("openrouter",r["config"],r["task"],r["cache_condition"])].append(r)
    output=[]
    for (platform,config,task,cache),rows in sorted(groups.items()):
        record={"platform":platform,"config":config,"task":task,"cache_condition":cache,"records":len(rows)}
        if platform=="chatgpt":
            for w in ("5h","week"):
                vals=[]
                for r in rows:
                    try:
                        val=batch_delta(r,w)
                        if val: vals.append(val)
                    except (KeyError,ValueError,TypeError):
                        pass
                n=sum(v[1] for v in vals)
                record[w+"_pp_per_request"]=sum(v[0] for v in vals)/n if n else None
                record[w+"_rounding_bound_pp"]=len(vals)/n if n else None
                record[w+"_valid_requests"]=n
            relevant=[r for r in runs if (r["config"],r["task"],r["cache_condition"])==(config,task,cache) and r["status"]=="ok"]
            record["mean_objective_score"]=mean([r.get("objective_score") for r in relevant])
            record["median_latency_seconds"]=median([r.get("latency_seconds") for r in relevant])
        else:
            good=[r for r in rows if r["status"]=="ok"]
            costs=[r.get("cost_usd") for r in rows]
            record.update(successful=len(good),known_cost_count=sum(c is not None for c in costs),
                          cost_per_success_usd=sum(costs)/len(good) if good and all(c is not None for c in costs) else None,
                          mean_cost_usd=mean(costs),
                          median_latency_seconds=median([r.get("latency_seconds") for r in good]),
                          mean_objective_score=mean([r.get("score",{}).get("objective_score") for r in good]),
                          cached_tokens_reported=sum(r.get("cached_tokens") is not None for r in rows),
                          cold_cache_violations=sum(r["cache_condition"]=="cold" and ((r.get("cached_tokens") or 0)>0 or (r.get("cache_write_tokens") or 0)>0) for r in rows))
        output.append(record)
    return output

def mean(vals):
    vals=[float(v) for v in vals if v is not None and v!=""]
    return statistics.mean(vals) if vals else None

def median(vals):
    vals=[float(v) for v in vals if v is not None and v!=""]
    return statistics.median(vals) if vals else None

def read_csv(path):
    if not path.exists(): return []
    with path.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--batches",type=Path,default=Path("results/chatgpt_batches.csv"))
    p.add_argument("--runs",type=Path,default=Path("results/chatgpt_runs.csv"))
    p.add_argument("--api",type=Path,default=Path("results/openrouter.jsonl"))
    a=p.parse_args()
    runs=read_csv(a.runs)
    for r in runs:
        if r["status"]=="ok":
            r["objective_score"]=score(json.loads(Path(r["truth_path"]).read_text(encoding="utf-8")),Path(r["answer_path"]).read_text(encoding="utf-8"))["objective_score"]
    api=[json.loads(line) for line in a.api.read_text(encoding="utf-8").splitlines() if line] if a.api.exists() else []
    print(json.dumps(summarize(read_csv(a.batches),api,runs),indent=2))
