import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from fixtures import TASKS,generate,sha
from bench import build_payload,usage_fields,prepare,validate_metadata
from score import score
from report import batch_delta,summarize

class BenchmarkTests(unittest.TestCase):
    def test_determinism_and_perfect_keys(self):
        with tempfile.TemporaryDirectory() as td:
            for task in TASKS:
                a=generate(task,1,Path(td)/"a")
                b=generate(task,1,Path(td)/"b")
                self.assertEqual(sha(a/"manifest.json"),sha(b/"manifest.json"))
                truth=json.loads((a/"truth.json").read_text())
                response={k:v for k,v in truth.items() if k not in ("kind","rubric","word_range")}
                if "word_range" in truth:
                    response["summary"]=" ".join(["word"]*truth["word_range"][0])
                self.assertEqual(score(truth,json.dumps(response))["objective_score"],1,task)
                if task in ("B02","B03"):
                    self.assertEqual((a/"image.png").read_bytes()[:8],b"\x89PNG\r\n\x1a\n")
    def test_duplicates_and_bad_json(self):
        t={"kind":"issues","issues":[{"section":"S01","category":"numerical"}]}
        a=json.dumps({"issues":t["issues"]*2})
        self.assertAlmostEqual(score(t,a)["f1"],2/3)
        self.assertFalse(score(t,"not JSON")["json_valid"])
        self.assertFalse(score(t,'{"issues":null}')["schema_pass"])
    def test_payload_cache_and_image(self):
        with tempfile.TemporaryDirectory() as td:
            folder=generate("B02",2,Path(td))
            cold=build_payload("test",folder/"image.png","openai/gpt-6.2-sol","openai","high",8192,"cold")
            self.assertEqual(cold["prompt_cache_options"],{"mode":"explicit"})
            self.assertFalse(cold["provider"]["allow_fallbacks"])
            self.assertTrue(cold["messages"][0]["content"][1]["image_url"]["url"].startswith("data:image/png;base64,"))
            warm=build_payload("test",None,"m","openai","medium",8192,"warm")
            self.assertNotIn("prompt_cache_options",warm)
    def test_metadata(self):
        m={"endpoints":[{"tag":"openai","supported_parameters":["reasoning","max_tokens"]}],"model":{"architecture":{"input_modalities":["text","image"]}}}
        validate_metadata(m,True,True)
        with self.assertRaises(ValueError): validate_metadata(m|{"endpoints":[]},True,True)
    def test_usage_null_not_zero(self):
        self.assertIsNone(usage_fields({})["cost_usd"])
        self.assertEqual(usage_fields({"usage":{"cost":0.012,"prompt_tokens_details":{"cached_tokens":0}}})["cached_tokens"],0)
    def test_batch(self):
        row={"reset_or_overlap":"no","count":"3","usage_5h_before_pct":"12","usage_5h_after_pct":"15"}
        self.assertEqual(batch_delta(row,"5h"),(3,3))
        self.assertIsNone(batch_delta(row|{"reset_or_overlap":"yes"},"5h"))
    def test_prepare_cold_warm(self):
        with tempfile.TemporaryDirectory() as td, patch("bench.ROOT",Path(td)):
            out=Path(td)/"prepared"
            a=prepare("B01",1,"sol-medium","cold",out)
            b=prepare("B01",1,"sol-medium","cold",out)
            self.assertNotEqual(sha(a/"prompt.txt"),sha(b/"prompt.txt"))
            a=prepare("B01",1,"sol-medium","warm",out)
            b=prepare("B01",1,"sol-medium","warm",out)
            self.assertEqual(sha(a/"prompt.txt"),sha(b/"prompt.txt"))

if __name__=="__main__": unittest.main()
