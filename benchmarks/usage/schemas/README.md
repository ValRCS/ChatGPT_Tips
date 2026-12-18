# Result formats

Copy the two CSV headers to ignored results/ and enter actual measurements. UTF-8 CSV, UTC ISO-8601 timestamps, consumed percentages (not fractions), seconds and USD. Empty fields mean unknown, not zero. Each batch is homogeneous. count includes all attempted requests and run_ids is a semicolon-delimited list. reset_or_overlap must be no/false/0 for a valid batch. Keep raw meter screenshots private.

chatgpt_runs.csv: answer_path and truth_path are local paths relative to working directory or absolute paths. status uses ok, incomplete, error_or_uncertain. Link batch_id to one non-overlapping batch; record actual UI selection in config (see configs/models.json).

openrouter.schema.json describes the append-only results/openrouter.jsonl structure. Each request also has a directory with run.json, request.json, raw response.json (if received), catalog.json, answer.txt, result.json and fixture hashes. No API key is stored. Raw generation may contain reasoning metadata; keep it private. Failed preflight does not create an inference row since there was no POST. Inference failures may have unknown cost. A successful response may still be invalid JSON.

report.py reports descriptive statistics. It includes all known costs even on incomplete attempts and flags cold cache violations; it does not automatically exclude violations from all aggregate values, so filter the input JSONL for clean-cold-only analysis. It reports known-cost mean, not an estimate of missing costs. Batch deltas are not attributed to individual runs. The objective scorer does not validate all narrative fields or assess prose quality.
