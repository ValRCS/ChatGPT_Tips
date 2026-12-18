"""Strict JSON parsing, objective subscore, and explicit human-review requirements."""
import argparse
import collections
import json
from pathlib import Path

def f1(expected, actual):
    e,a=collections.Counter(expected),collections.Counter(actual)
    tp=sum((e&a).values())
    precision=tp/sum(a.values()) if a else 0
    recall=tp/sum(e.values()) if e else 0
    return {"precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0}

def score(truth, response):
    result={"json_valid":False,"objective_score":0,"human_review":truth.get("rubric")}
    try:
        def reject_constant(value):
            raise ValueError(value)
        answer=json.loads(response,parse_constant=reject_constant)
        result["json_valid"]=True
        if not isinstance(answer,dict):
            raise ValueError("expected object")
        kind=truth["kind"]
        if kind=="facts":
            facts=answer["facts"]
            if not isinstance(facts,dict):
                raise ValueError("facts must be object")
            correct=sum(type(facts.get(k)) is type(v) and facts[k]==v for k,v in truth["facts"].items())
            total=len(truth["facts"])
            result.update(objective_score=correct/total,correct=correct,total=total)
            if "word_range" in truth:
                words=len(answer["summary" if "summary" in answer else "explanation"].split())
                result.update(word_count=words,length_pass=truth["word_range"][0]<=words<=truth["word_range"][1])
        else:
            field="objects" if kind=="objects" else "issues"
            keys=("row","column","shape","color") if kind=="objects" else ("section","category")
            def tuples(items):
                if not isinstance(items,list):
                    raise ValueError("expected array")
                out=[]
                for x in items:
                    if not isinstance(x,dict):
                        raise ValueError("expected object")
                    t=tuple(x[k] for k in keys)
                    if any(type(v) is not (int if k in ("row","column") else str) for k,v in zip(keys,t)):
                        raise ValueError("invalid field type")
                    out.append(t)
                return out
            expected,actual=tuples(truth[field]),tuples(answer[field])
            result.update(f1(expected,actual))
            result["objective_score"]=result["f1"]
            if kind=="objects":
                extras=[k for k in truth if k not in ("kind","objects")]
                checks=[type(answer.get(k)) is int and answer[k]==truth[k] for k in extras]
                result["order_pass"]=actual==expected
                result["extra_accuracy"]=sum(checks)/len(checks)
                result["objective_score"]=(result["f1"]+result["extra_accuracy"])/2
        result["schema_pass"]=True
    except (ValueError,TypeError,KeyError,AttributeError) as err:
        result.update(objective_score=0,schema_pass=False,error=str(err))
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("truth",type=Path)
    p.add_argument("answer",type=Path)
    a=p.parse_args()
    print(json.dumps(score(json.loads(a.truth.read_text(encoding="utf-8")),a.answer.read_text(encoding="utf-8")),indent=2))
