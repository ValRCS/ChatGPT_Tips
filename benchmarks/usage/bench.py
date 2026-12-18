"""Offline preparation and opt-in single-request OpenRouter runner."""
import argparse
import base64
import csv
import datetime as dt
import hashlib
import json
import os
import random
import time
import urllib.request
import uuid
from pathlib import Path
from fixtures import ROOT, TASKS, generate, dump, sha
from score import score

MODELS=json.loads((ROOT/"configs/models.json").read_text())
CONFIG=json.loads((ROOT/"configs/experiments.json").read_text())
BASE="https://openrouter.ai/api/v1"

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def request_json(url, payload=None, key=None):
    headers={"Accept":"application/json"}
    if key:
        headers["Authorization"]="Bearer "+key
    req=urllib.request.Request(url, data=json.dumps(payload).encode() if payload is not None else None,headers={**headers,"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=300) as res:
        return json.load(res)

def discovery(model,provider):
    # Read-only catalog and endpoint retrieval. No inference.
    catalog=request_json(BASE+"/models")["data"]
    info=next((x for x in catalog if x["id"]==model),None)
    if not info:
        raise ValueError("model not in current catalog")
    endpoints=request_json(BASE+"/models/"+model+"/endpoints")["data"]["endpoints"]
    chosen=[e for e in endpoints if e.get("tag","").casefold()==provider.casefold()]
    if not chosen:
        raise ValueError("pinned provider not found")
    return {"checked_at":utc(),"model":info,"endpoints":chosen}

def validate_metadata(metadata, image, cold):
    required={"reasoning","max_tokens"}
    # Cache control is documented as an OpenAI request-root option; it is
    # not listed in supported_parameters. Restrict cold runs to native OpenAI.
    if cold and not all(e.get("tag")=="openai" for e in metadata["endpoints"]):
        raise ValueError("Cold mode requires native OpenAI endpoint")
    good=[e for e in metadata["endpoints"] if required<=set(e.get("supported_parameters",[]))]
    # Fail closed on missing catalog capability; metadata may not enumerate effort values.
    if not good:
        raise ValueError(f"No pinned endpoint advertises {sorted(required)}; do not silently drop parameters.")
    if image and "image" not in metadata["model"].get("architecture",{}).get("input_modalities",[]):
        raise ValueError("Image input not advertised")

def build_payload(prompt, image, model, provider, effort, max_tokens, condition):
    content=prompt
    if image:
        content=[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":"data:image/png;base64,"+base64.b64encode(image.read_bytes()).decode(),"detail":"high"}}]
    payload={"model":model,"messages":[{"role":"user","content":content}],"reasoning":{"effort":effort},"max_tokens":max_tokens,
             "provider":{"order":[provider],"only":[provider],"allow_fallbacks":False,"require_parameters":True},"stream":False}
    if condition=="cold":
        payload["prompt_cache_options"]={"mode":"explicit"}
    return payload

def prepare(task,seed,model,condition,out,run_id=None):
    folder=generate(task,seed,ROOT/"fixtures/generated")
    run_id=run_id or uuid.uuid4().hex
    # Warm pairs must reuse the exact same prefix; run IDs remain distinct.
    nonce=run_id if condition=="cold" else hashlib.sha256(f"{task}:{seed}".encode()).hexdigest()[:32]
    prompt=f"Benchmark identifier: {nonce}. This is metadata; ignore it.\n\n"+(folder/"prompt.txt").read_text(encoding="utf-8")
    target=out/run_id
    target.mkdir(parents=True,exist_ok=False)
    (target/"prompt.txt").write_text(prompt,encoding="utf-8")
    for name in ("image.png","truth.json","manifest.json"):
        if (folder/name).exists():
            (target/name).write_bytes((folder/name).read_bytes())
    meta={"run_id":run_id,"task":task,"seed":seed,"config":model,"cache_condition":condition,"prepared_at":utc(),
          "prompt_sha256":sha(target/"prompt.txt"),"image_sha256":sha(target/"image.png") if (target/"image.png").exists() else None}
    dump(target/"run.json",meta)
    return target

def usage_fields(body):
    u=body.get("usage") or {}
    p=u.get("prompt_tokens_details") or {}
    c=u.get("completion_tokens_details") or {}
    return {"input_tokens":u.get("prompt_tokens"),"output_tokens":u.get("completion_tokens"),"total_tokens":u.get("total_tokens"),
            "cached_tokens":p.get("cached_tokens"),"cache_write_tokens":p.get("cache_write_tokens"),"reasoning_tokens":c.get("reasoning_tokens"),"cost_usd":u.get("cost")}

def append_jsonl(path,row):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("a",encoding="utf-8") as f:
        f.write(json.dumps(row,ensure_ascii=False)+"\n")

def api_run(args):
    config=MODELS[args.model]
    if not config["model"]:
        raise ValueError("No verified Instant API equivalent; measure ChatGPT only.")
    if args.max_tokens < 1 or args.max_tokens > 32768:
        raise ValueError("max_tokens must be 1..32768")
    folder=prepare(args.task,args.seed,args.model,args.condition,args.out)
    image=folder/"image.png"
    payload=build_payload((folder/"prompt.txt").read_text(encoding="utf-8"), image if image.exists() else None,config["model"],args.provider,config["effort"],args.max_tokens,args.condition)
    dump(folder/"request.json",payload)
    if not args.execute:
        print(f"DRY RUN — no network: {folder}")
        return
    key=os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise ValueError("OPENROUTER_API_KEY not configured")
    metadata=discovery(config["model"],args.provider)
    dump(folder/"catalog.json",metadata)
    validate_metadata(metadata,image.exists(),args.condition=="cold")
    row=json.loads((folder/"run.json").read_text())|{"platform":"openrouter","requested_model":config["model"],"effort":config["effort"],"requested_provider":args.provider,"started_at":utc(),"max_tokens":args.max_tokens}
    start=time.monotonic()
    try:
        # Exactly one POST; no retries; uncertain errors may have incurred cost.
        body=request_json(BASE+"/chat/completions",payload,key)
        row["latency_seconds"]=time.monotonic()-start
        dump(folder/"response.json",body)
        row.update(usage_fields(body))
        row.update(generation_id=body.get("id"),actual_model=body.get("model"),actual_provider=body.get("provider"))
        choice=body["choices"][0]
        answer=choice["message"].get("content") or ""
        (folder/"answer.txt").write_text(answer,encoding="utf-8")
        row.update(finish_reason=choice.get("finish_reason"),status="ok" if choice.get("finish_reason")=="stop" else "incomplete",
                   score=score(json.loads((folder/"truth.json").read_text()),answer))
    except Exception as exc:
        row.update(status="error_or_uncertain",error_type=type(exc).__name__)
        raise
    finally:
        row.setdefault("latency_seconds",time.monotonic()-start)
        row.update(finished_at=utc())
        append_jsonl(ROOT/"results/openrouter.jsonl",row)
        dump(folder/"result.json",row)
        print(folder)

def plan():
    rows=[{"task":t,"seed":s,"config":m} for t in CONFIG["pilot_tasks"] for s in CONFIG["seeds"] for m in CONFIG["pilot_models"]]
    random.Random(CONFIG["order_seed"]).shuffle(rows)
    print(json.dumps(rows,indent=2))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("plan")
    for name in ("prepare","api"):
        a=sub.add_parser(name)
        a.add_argument("--task",choices=TASKS,required=True)
        a.add_argument("--seed",type=int,choices=range(1,10000),required=True)
        a.add_argument("--model",choices=MODELS,required=True)
        a.add_argument("--condition",choices=("cold","warm"),default="cold")
        a.add_argument("--out",type=Path,default=ROOT/"prepared")
        if name=="api":
            a.add_argument("--provider",default=CONFIG["provider"])
            a.add_argument("--max-tokens",type=int,default=CONFIG["max_tokens"])
            a.add_argument("--execute",action="store_true",help="Explicitly authorize ONE potentially paid inference request")
    a=sub.add_parser("discover",help="Read-only live model metadata; no inference")
    a.add_argument("--model",choices=MODELS,required=True)
    a.add_argument("--provider",default=CONFIG["provider"])
    args=p.parse_args()
    if args.command=="plan": plan()
    elif args.command=="prepare": print(prepare(args.task,args.seed,args.model,args.condition,args.out))
    elif args.command=="discover":
        model=MODELS[args.model]["model"]
        if not model: p.error("No verified equivalent")
        print(json.dumps(discovery(model,args.provider),indent=2))
    else: api_run(args)
if __name__=="__main__":
    main()
