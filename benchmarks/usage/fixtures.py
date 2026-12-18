"""Generate deterministic, original fixtures and exact answer keys; no network."""
import argparse
import hashlib
import itertools
import json
import random
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TASKS = tuple(f"B{i:02}" for i in range(1, 8))
COLORS = {"red": (220, 40, 40), "blue": (35, 90, 220), "green": (30, 155, 70), "yellow": (235, 190, 25)}

def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def png_grid(rng, path, width, height, rows, cols):
    # Pure Python RGB PNG, no external image libraries or font dependencies.
    pixels = bytearray(b"\xf4\xf4\xf4" * (width * height))
    objects = []
    cw, ch = width // cols, height // rows
    radius = min(cw, ch) // 3
    for row in range(1, rows + 1):
        for col in range(1, cols + 1):
            shape = rng.choice(("circle", "square", "triangle"))
            color = rng.choice(tuple(COLORS))
            objects.append(dict(row=row, column=col, shape=shape, color=color))
            cx, cy = (col - 1) * cw + cw // 2, (row - 1) * ch + ch // 2
            rgb = bytes(COLORS[color])
            for y in range(-radius, radius+1):
                for x in range(-radius, radius+1):
                    inside = (x*x+y*y <= radius*radius if shape == "circle" else
                              abs(x) <= radius if shape == "square" else
                              2*abs(x) <= y+radius)
                    if inside:
                        i = ((cy+y)*width+cx+x)*3
                        pixels[i:i+3] = rgb
    def chunk(name, data):
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name+data))
    raw = b"".join(b"\0"+pixels[y*width*3:(y+1)*width*3] for y in range(height))
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB",width,height,8,2,0,0,0)) +
                     chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    return objects

def report(rng, flawed):
    n = rng.randrange(100, 160)
    sections = [
        f"S01: The objective is to compare two cataloguing workflows A and B. The study observed {n} records per workflow, chosen by convenience from one library.",
        f"S02: Workflow A processed {n} records, with {n-10} successes and 10 failures. Workflow B processed {n} records, with {n-5} successes and 5 failures.",
        "S03: This was an observational pilot. There was no random assignment, no control for staff experience, and no independent validation.",
        "S04: The measured outcome was whether a record passed the local acceptance checklist. No user satisfaction or long-term reliability outcome was collected.",
        "S05: The results suggest B had more accepted records in this pilot. Generalization beyond this library requires another study."
    ]
    # Long-input neutral observations, each with a distinct ID and seed-derived values.
    for i in range(6, 61):
        day = rng.randrange(1, 29)
        sections.append(f"S{i:02}: On day {day}, the observer documented the local cataloguing environment. The team recorded the order of the work, the availability of the reference material, and whether the checklist was available at the workstation. These notes describe administrative conditions only. They are not additional measurements of acceptance, do not change the sample size, and do not establish causal effects. No comparison outside the pilot site was attempted.")
    issues = {}
    if flawed:
        bad = [
            ("numerical", f"A had {n-9} successful records and 10 failures out of {n}."),
            ("numerical", f"B had {n-5} successes and 6 failures out of {n}."),
            ("numerical", f"The combined sample contained {2*n+3} records."),
            ("contradiction", "Records were assigned randomly to workflows."),
            ("contradiction", "Independent reviewers validated every acceptance decision."),
            ("contradiction", "User satisfaction was collected as a measured outcome."),
            ("causal", "The workflow itself caused the entire improvement in acceptance."),
            ("causal", "The pilot proves workflow B eliminated every staff-experience effect."),
            ("methodology", "For the follow-up proposed here, select only previously successful records to estimate the overall acceptance rate."),
            ("methodology", "For the follow-up proposed here, let only the vendor of B judge both workflows using different checklists."),
            ("generalization", "The results apply to every library worldwide without further testing."),
            ("generalization", "The acceptance result establishes long-term reliability for all cataloguing technologies."),
        ]
        for idx, (cat, line) in zip(rng.sample(range(5, 60), len(bad)), bad):
            sid = f"S{idx+1:02}"
            sections[idx] += " " + line
            issues[sid] = cat
    return "\n\n".join(sections), issues, {"records_per_workflow":n,"a_successes":n-10,"b_successes":n-5,
         "design":"observational","sampling":"convenience","sites":1,"random_assignment":False,"independent_validation":False}

def generate(task, seed, root):
    rng = random.Random(seed)
    folder = root / task / f"{seed:04}"
    folder.mkdir(parents=True, exist_ok=True)
    no_tools = " Do not browse, execute code, or use external tools. Return only valid JSON (no Markdown)."
    image = None
    if task == "B01":
        variants = [
            ("process and thread", {"separate_address_spaces":"process","shared_address_space":"thread","own_stack":"thread"}),
            ("TCP and UDP", {"connection_oriented":"TCP","datagram_oriented":"UDP","ordered_reliable_byte_stream":"TCP"}),
            ("stack and queue", {"last_in_first_out":"stack","first_in_first_out":"queue","push_pop":"stack"})]
        topic, facts = variants[(seed-1)%len(variants)]
        prompt = f"Explain {topic} in 150–200 words. Return a JSON object with explanation (string) and facts (object), assigning each of these properties to the typical applicable concept: {', '.join(facts)}. Assume conventional textbook definitions."
        truth = {"kind":"facts","facts":facts,"word_range":[150,200],"rubric":"Check conceptual accuracy of explanation, qualifications and example manually."}
    elif task in ("B02","B03"):
        rows, cols, w, h = (3,3,1024,1024) if task=="B02" else (4,7,1920,1080)
        image = folder / "image.png"
        objects = png_grid(rng,image,w,h,rows,cols)
        prompt = f"Classify all objects in the {rows}-row by {cols}-column grid. Return an object with objects (array of objects each with shape: circle|square|triangle, color: red|blue|green|yellow, row and column as 1-based integers) and total_objects (integer). Order row-major."
        truth = {"kind":"objects","objects":objects,"total_objects":len(objects)}
        if task=="B03":
            prompt += " Also return same_color_horizontal_pairs (number of adjacent same-color pairs in the same row) and triangles_above_middle (number of triangles in rows 1 and 2)."
            truth.update(same_color_horizontal_pairs=sum(a["row"]==b["row"] and a["color"]==b["color"] for a,b in zip(objects,objects[1:])),
                         triangles_above_middle=sum(a["shape"]=="triangle" and a["row"]<=2 for a in objects))
    elif task in ("B04","B05"):
        doc, issues, facts = report(rng,task=="B05")
        (folder/"document.txt").write_text(doc+"\n",encoding="utf-8")
        if task=="B04":
            prompt = "Summarize the following report in 400–500 words. Return summary (string) and facts (object) with keys records_per_workflow, a_successes, b_successes, design, sampling, sites, random_assignment, independent_validation. Preserve objectives, findings and limitations."
            truth = {"kind":"facts","facts":facts,"word_range":[400,500],"rubric":"Check summary faithfulness and coverage manually."}
        else:
            prompt = "Audit the following report. Return an object with issues (array of objects with section: Sxx, category: numerical|contradiction|causal|methodology|generalization, evidence, explanation, severity: low|medium|high). Identify planted errors, not merely limitations that are honestly disclosed. Give one primary category per offending section."
            truth = {"kind":"issues","issues":[{"section":k,"category":v} for k,v in sorted(issues.items())],"rubric":"Manually check evidence, rationale, severity and valid unanticipated findings."}
        prompt += "\n\n"+doc
    elif task=="B06":
        prompt = "Review these independent Python functions (each assumes valid inputs of the stated type). Return issues (array with section: Fxx, category: boundary|state|logic, explanation). Identify one defect per defective function; do not flag correct functions."
        cases = [
            ("F01","def total(xs):\n    return sum(xs[:-1])","Return sum of all items.","boundary"),
            ("F02","def append_item(x, xs=[]):\n    xs.append(x)\n    return xs","Independent list on calls without xs.","state"),
            ("F03","def is_even(n):\n    return n % 2 == 1","Return whether integer is even.","logic"),
            ("F04","def first(xs):\n    return xs[0]","Return None on empty list, otherwise first.","boundary"),
            ("F05","def maximum(a,b):\n    return min(a,b)","Return greater number.","logic"),
            ("F06","def length(xs):\n    return len(xs)","Return list length.",None)]
        rng.shuffle(cases)
        prompt += "\n\n"+"\n\n".join(f"{i}: {spec}\n{code}" for i,code,spec,_ in cases)
        truth = {"kind":"issues","issues":[{"section":i,"category":cat} for i,_,_,cat in cases if cat],"rubric":"Check explanations manually."}
    else:
        costs = [[rng.randrange(10,100) for _ in range(5)] for _ in range(5)]
        candidates = sorted((sum(costs[i][p[i]] for i in range(5)),p) for p in itertools.permutations(range(5)))
        if candidates[0][0]==candidates[1][0]:
            return generate_unique_logic(task,seed,root,rng)
        truth = {"kind":"facts","facts":{"assignment":[i+1 for i in candidates[0][1]],"total_cost":candidates[0][0]}}
        prompt = f"Assign five workers to five jobs, one each, minimizing total cost. Matrix rows=workers, columns=jobs: {costs}. Return facts object with assignment (list of job numbers 1–5 in worker order) and total_cost (integer)."
    # Place no-tools instruction before document/code, not after data.
    heading, sep, body = prompt.partition("\n\n")
    prompt = heading + no_tools + (sep+body if sep else "")
    return save(folder,task,seed,prompt,truth,image)

def generate_unique_logic(task,seed,root,rng):
    # Deterministic tie break by regenerating a matrix with the same seeded RNG.
    while True:
        costs = [[rng.randrange(10,100) for _ in range(5)] for _ in range(5)]
        c = sorted((sum(costs[i][p[i]] for i in range(5)),p) for p in itertools.permutations(range(5)))
        if c[0][0]!=c[1][0]:
            break
    prompt=f"Assign five workers to five jobs, one each, minimizing total cost. Matrix rows=workers, columns=jobs: {costs}. Return facts object with assignment (list of job numbers 1–5 in worker order) and total_cost (integer). Do not browse, execute code, or use external tools. Return only valid JSON (no Markdown)."
    return save(root/task/f"{seed:04}",task,seed,prompt,{"kind":"facts","facts":{"assignment":[i+1 for i in c[0][1]],"total_cost":c[0][0]}},None)

def save(folder,task,seed,prompt,truth,image):
    (folder/"prompt.txt").write_text(prompt+"\n",encoding="utf-8")
    dump(folder/"truth.json",truth)
    manifest={"task":task,"seed":seed,"files":{p.name:sha(p) for p in sorted(folder.iterdir()) if p.is_file() and p.name!="manifest.json"}}
    dump(folder/"manifest.json",manifest)
    return folder

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=ROOT/"fixtures"/"generated")
    p.add_argument("--seeds",type=int,nargs="+",default=[1,2,3])
    p.add_argument("--tasks",choices=TASKS,nargs="+",default=TASKS)
    args=p.parse_args()
    for task in args.tasks:
        for seed in args.seeds:
            print(generate(task,seed,args.root))
