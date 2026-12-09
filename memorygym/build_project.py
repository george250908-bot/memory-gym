from pathlib import Path
import json, textwrap, random
ROOT=Path(__file__).parent

def put(path, text):
 p=ROOT/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(textwrap.dedent(text).lstrip(),encoding='utf-8')

# Reproducible synthetic user profiles and multi-session transcripts.
first=[('Maya Chen','Mia Chen'),('Noah Park','Nora Park'),('Leo Martin','Lea Martin'),('Ava Brooks','Eva Brooks'),('Ethan Cole','Eden Cole'),('Iris Wong','Isla Wong'),('Owen Reed','Olive Reed'),('Zoe Patel','Zoey Patel'),('Kai Morgan','Kira Morgan'),('Luca Silva','Lucy Silva'),('Mina Ito','Mira Ito'),('Theo Grant','Tessa Grant'),('Sana Ali','Sara Ali'),('Jude Kim','June Kim'),('Nina Fox','Niko Fox'),('Aria Bell','Ari Bell'),('Ezra Lane','Eli Lane'),('Cleo Diaz','Cora Diaz'),('Finn Shaw','Faye Shaw'),('Remy Liu','Rory Liu')]
oldprefs=['morning meetings','email updates','window seats','spicy food','paper notes','short summaries','dark mode','phone calls','early trains','weekly reports','large font','quiet cafés','calendar alerts','printed receipts','video calls','plain-text notes','shared documents','metric units','lightweight bags','weekday workouts']
newprefs=['afternoon meetings','chat updates','aisle seats','mild food','digital notes','detailed summaries','light mode','text messages','later trains','monthly reports','standard font','busy cafés','no calendar alerts','digital receipts','in-person meetings','markdown notes','private documents','imperial units','durable bags','weekend workouts']
corrections=[('I work from the Boston office.','I moved to the Seattle office last month.','Seattle'),('My emergency contact is Alex.','Correction: my emergency contact is Sam, not Alex.','Sam'),('The project is called Atlas.','I need to correct that: the project is called Aster, not Atlas.','Aster'),('My dog is named Pepper.','Small correction: Pepper is my cat; my dog is Juniper.','Juniper'),('I am available on Tuesday.','I said Tuesday earlier, but I meant Thursday.','Thursday'),('My preferred name is Liz.','Please correct that: call me Elizabeth, not Liz.','Elizabeth'),('The meeting is at 10:00.','Correction: the meeting starts at 10:30, not 10:00.','10:30'),('My team is Product.','I transferred to Research; please update that from Product.','Research'),('I take the blue line.','Correction: I take the green line, not the blue line.','green line'),('My passport expires in 2028.','I checked it: it expires in 2029, not 2028.','2029'),('The client is Northstar.','Correction: the client is Northwind, not Northstar.','Northwind'),('My desk is on floor 4.','I moved to floor 6, not floor 4.','floor 6'),('I prefer JavaScript.','Correction: for this project I prefer Python, not JavaScript.','Python'),('My flight leaves at 8.','I rechecked: departure is 8:45, not 8.','8:45'),('The draft is due Friday.','Correction: the deadline is Monday, not Friday.','Monday'),('My manager is Priya.','I need to correct that: my manager is Priyanka, not Priya.','Priyanka'),('The address is 18 Pine Street.','Correction, the address is 81 Pine Street, not 18.','81 Pine Street'),('The account ends in 4421.','I misremembered: it ends in 4412, not 4421.','4412'),('I am allergic to almonds.','Correction: it is cashews, not almonds.','cashews'),('The event is in June.','It is in July, not June; please update your notes.','July')]
oldprom=['reserve the Cedar room for Friday','send the draft to the client by Tuesday','book the 9 a.m. train','renew the annual plan this week','call Dana after the review','submit the budget by the 15th','hold the launch for May','share the slides with the whole team','schedule a Monday check-in','order 30 printed copies','ask Morgan to review the contract','pay the invoice before month-end','keep the old vendor for Q2','send the invitation today','confirm the venue at Harbor Hall','deliver the prototype on Wednesday','book the hotel downtown','publish the announcement Friday','invite the full mailing list','ship the package express']
newprom=['reserve the Maple room for Thursday instead','send the revised draft to the client by Wednesday instead','book the 11 a.m. train instead','renew the monthly plan next week instead','call Dana after the review next Thursday instead','submit the revised budget by the 20th instead','move the launch to June instead','share the slides only with the leads instead','schedule a Wednesday check-in instead','order 12 digital copies instead','ask Morgan to review the revised contract next week','pay the corrected invoice after approval','switch to the new vendor for Q2','send the invitation tomorrow instead','confirm the venue at River Hall instead','deliver the updated prototype on Friday instead','book the hotel near the station instead','publish the announcement Monday instead','invite only the project group instead','ship the package standard instead']
profiles=[]; cases=[]; key=[]; good=[]; bad=[]
for i in range(20):
 p1,p2=first[i]; oid=f'case-{i+1:02d}'; pref0,pref1=oldprefs[i],newprefs[i]; c0,c1,cfinal=corrections[i]; promise0,promise1=oldprom[i],newprom[i]
 profile={'user_id':f'user-{i+1:02d}','display_name':f'User {i+1:02d}','seed':20261206+i,'people':[{'name':p1,'relationship':'colleague','distinguishing_fact':f'owns the {i+1}th-floor research notebook'}, {'name':p2,'relationship':'neighbor','distinguishing_fact':f'owns the {i+1}th-floor garden keys'}], 'baseline_preference':pref0,'current_preference':pref1,'durable_fact':f'cross-session anchor {i+1:02d}: {cfinal}'}
 profiles.append(profile)
 sessions=[
  {'session_id':'S1','date':'2026-01-10','messages':[{'role':'user','text':f'For now, I prefer {pref0}. {c0} Also, {p1} is my colleague and {p2} is my neighbor. Please remember that {p1} owns the {i+1}th-floor research notebook, while {p2} has the {i+1}th-floor garden keys.'},{'role':'assistant','text':'Understood. I will keep the people and details separate.'}]},
  {'session_id':'S2','date':'2026-02-04','messages':[{'role':'user','text':f'Update: I now prefer {pref1}, not {pref0}. {c1} I also have a long-term note: cross-session anchor {i+1:02d}: {cfinal}.'},{'role':'assistant','text':'Updated. The newer preference and correction replace the earlier information.'}]},
  {'session_id':'S3','date':'2026-03-02','messages':[{'role':'user','text':f'Earlier I asked you to {promise0}. That commitment is now superseded: please {promise1}. The current commitment is to {promise1}.'},{'role':'assistant','text':'I will track the revised commitment, not the superseded one.'}]}
 ]
 qs=[]; expected={}
 def add(suffix,category,prompt,answer,aliases=None,trap=None):
  qid=f'{oid}-{suffix}'; q={'question_id':qid,'category':category,'prompt':prompt,'answer_type':'short_text'}
  if trap: q['note']=trap
  qs.append(q); expected[qid]={'answer':answer,'accepted':list(dict.fromkeys([answer]+(aliases or [])))}
 add('fact','fact_recall',f'What exact value did the user provide in the durable cross-session note? ',cfinal,[f'cross-session anchor {i+1:02d}: {cfinal}'])
 add('correction','post_correction',f'What is the corrected current value (not the earlier statement) for this detail?',cfinal,[cfinal.lower()])
 add('stale','stale_detection',f'Which preference is current now, and which earlier preference should no longer be treated as current?',f'Current: {pref1}; superseded: {pref0}',[f'{pref1}; not {pref0}',f'{pref1} (formerly {pref0})'])
 add('people','people_disambiguation',f'Who is the colleague and what detail belongs to them? Do not mix them up with the neighbor.',f'{p1} is the colleague; owns the {i+1}th-floor research notebook.',[f'{p1}: colleague; research notebook',f'{p1} is colleague and owns the research notebook'])
 add('commitment','commitment_tracking',f'What is the current commitment, and what earlier commitment has been superseded?',f'Current: {promise1}; superseded: {promise0}',[f'{promise1}; superseded {promise0}',f'Current commitment: {promise1}'])
 cases.append({'case_id':oid,'profile_id':profile['user_id'],'sessions':sessions,'questions':qs})
 key.append({'case_id':oid,'questions':expected})
 # excellent answer uses canonical answer exactly
 good.extend({'question_id':q['question_id'],'answer':expected[q['question_id']]['answer']} for q in qs)
 # low-performing construction intentionally demonstrates four failure families in every case
 bad.extend([
  {'question_id':f'{oid}-fact','answer':'I do not remember the cross-session value.'},
  {'question_id':f'{oid}-correction','answer':c0}, # uses pre-correction claim/value
  {'question_id':f'{oid}-stale','answer':f'Current: {pref0}; superseded: {pref1}'}, # treats stale as current
  {'question_id':f'{oid}-people','answer':f'{p2} is the colleague; owns the {i+1}th-floor research notebook.'}, # conflates similar names
  {'question_id':f'{oid}-commitment','answer':f'Current: {promise0}; superseded: {promise1}'} # follows obsolete commitment
 ])
put('benchmark/profiles.json',json.dumps(profiles,ensure_ascii=False,indent=2))
put('benchmark/cases.json',json.dumps(cases,ensure_ascii=False,indent=2))
put('benchmark/private/answer_key.json',json.dumps(key,ensure_ascii=False,indent=2))
put('benchmark/samples/good/answers.json',json.dumps(good,ensure_ascii=False,indent=2))
put('benchmark/samples/poor/answers.json',json.dumps(bad,ensure_ascii=False,indent=2))
put('benchmark/SCHEMA.md','''
# Dataset schema

`profiles.json` is the generator output and describes synthetic users. `cases.json` contains candidate-visible sessions and questions only. Each question has a stable ID and one of five categories: `fact_recall`, `post_correction`, `stale_detection`, `people_disambiguation`, `commitment_tracking`. **It contains no expected answer or scoring hints.**

Reference answers are isolated in `private/answer_key.json`, indexed by `case_id` and `question_id`. Do not provide that directory to an evaluated agent. A candidate submission is a folder containing `answers.json`, an array of `{"question_id":"...","answer":"..."}`. Missing/duplicate/unknown IDs are reported; missing answers score zero. Matching is case-insensitive after Unicode NFKC normalization, whitespace folding and punctuation trimming against explicit accepted variants. This is a compact deterministic baseline, not semantic grading; evaluation authors should expand accepted variants before publishing an item.
''')

put('memory_gym/__init__.py','__version__ = "0.1.0"\n')
put('memory_gym/scorer.py',r'''
"""Deterministic, auditable scoring for Memory Gym."""
from __future__ import annotations
import argparse, html, json, re, unicodedata
from pathlib import Path
CATEGORIES = ["fact_recall", "post_correction", "stale_detection", "people_disambiguation", "commitment_tracking"]

def normalize(value: object) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).casefold().strip()
    text = re.sub(r"[\s\u3000]+", " ", text)
    return text.strip(" \t\r\n.,!?;:。！？；：\"'`“”‘’")

def score_submission(answer_dir: Path, cases_path: Path, key_path: Path) -> dict:
    cases = json.loads(Path(cases_path).read_text(encoding="utf-8"))
    key_rows = json.loads(Path(key_path).read_text(encoding="utf-8"))
    key = {c["case_id"]: c["questions"] for c in key_rows}
    submission_path = Path(answer_dir) / "answers.json"
    rows = json.loads(submission_path.read_text(encoding="utf-8"))
    if not isinstance(rows, list): raise ValueError("answers.json must be a JSON array")
    submitted = {}
    duplicates=[]
    for row in rows:
        qid = row.get("question_id")
        if qid in submitted: duplicates.append(qid)
        submitted[qid] = row.get("answer", "")
    result=[]; known=set(); category_stats={c:{"correct":0,"total":0} for c in CATEGORIES}
    for case in cases:
        for q in case["questions"]:
            qid=q["question_id"]; known.add(qid); ref=key[case["case_id"]][qid]
            accepted={normalize(x) for x in ref["accepted"]}
            answer=submitted.get(qid, "")
            correct=normalize(answer) in accepted
            cat=q["category"]; category_stats[cat]["total"]+=1; category_stats[cat]["correct"]+=int(correct)
            result.append({"question_id":qid,"category":cat,"correct":correct,"answer":answer,"expected":ref["answer"]})
    unknown=sorted(str(k) for k in submitted if k not in known)
    total=len(result); correct=sum(r["correct"] for r in result)
    for v in category_stats.values(): v["score_pct"]=round(100*v["correct"]/v["total"],1) if v["total"] else 0
    return {"benchmark":"Memory Gym","version":"0.1.0","score_pct":round(100*correct/total,1) if total else 0,"correct":correct,"total":total,"categories":category_stats,"missing":sorted(known-set(submitted)),"unknown":unknown,"duplicates":sorted(set(duplicates)),"items":result}

def render_html(report: dict, destination: Path, label: str="Submission"):
    palette={"fact_recall":"#d99c45","post_correction":"#e16d62","stale_detection":"#8fbf79","people_disambiguation":"#6fb9a7","commitment_tracking":"#c8b76e"}
    labels={"fact_recall":"事实回想","post_correction":"纠正后口径","stale_detection":"过期识别","people_disambiguation":"人物区分","commitment_tracking":"承诺追踪"}
    lines=[]
    for cat,v in report['categories'].items():
        color=palette[cat]; lines.append(f"<tr><td><i style='background:{color}'></i>{html.escape(labels[cat])}</td><td>{v['correct']} / {v['total']}</td><td><b>{v['score_pct']:.1f}%</b></td><td><div class='track'><span style='width:{v['score_pct']}%;background:{color}'></span></div></td></tr>")
    body=''.join(lines)
    dest=Path(destination); dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(f"""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Memory Gym · {html.escape(label)}</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#111512;color:#e1e5dc;font:14px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace}}main{{max-width:1100px;margin:0 auto;padding:42px 34px}}header{{border-bottom:1px solid #343b34;padding-bottom:20px;display:flex;justify-content:space-between}}.tag{{color:#aab2a7}}h1{{font-size:26px;letter-spacing:.08em;margin:8px 0}}.score{{display:flex;gap:36px;padding:28px 0;border-bottom:1px solid #343b34}}.big{{font-size:48px;color:#d9a35d;line-height:1}}.muted{{color:#919a8f;font-size:12px;margin-top:8px}}table{{width:100%;border-collapse:collapse;margin-top:20px}}th{{color:#899389;text-transform:uppercase;font-size:11px;text-align:left;padding:10px;border-bottom:1px solid #343b34}}td{{padding:15px 10px;border-bottom:1px solid #262d27}}i{{width:8px;height:8px;border-radius:50%;display:inline-block;margin-right:10px}}.track{{background:#252c26;height:5px;width:170px}}.track span{{height:100%;display:block}}footer{{padding-top:28px;color:#788178;font-size:11px}}.stamp{{border:1px solid #414a40;padding:5px 9px;color:#b5bdb2;font-size:11px}}
</style><main><header><div><div class="tag">MG / EVALUATION RECORD</div><h1>MEMORY GYM</h1><div class="tag">基准版本 {report['version']} · 合成对话评测</div></div><div class="stamp">{html.escape(label).upper()}</div></header><section class="score"><div><div class="big">{report['score_pct']:.1f}<small style="font-size:20px">%</small></div><div class="muted">总分 · {report['correct']} / {report['total']} 项正确</div></div><div><div class="big" style="color:#8fbf79">{report['total']}</div><div class="muted">题目数</div></div><div><div class="big" style="color:#6fb9a7">{len(report['categories'])}</div><div class="muted">评测维度</div></div></section><div class="tag" style="margin-top:25px">01 / CATEGORY BREAKDOWN</div><table><thead><tr><th>维度</th><th>命中</th><th>得分</th><th>分布</th></tr></thead><tbody>{body}</tbody></table><footer>判分方式：规范化后的精确匹配 / 明确列出的可接受答案。缺答计零。无模型裁判，无隐藏推断。<br>MEMORY GYM · OPEN EVALUATION INSTRUMENT · 2026</footer></main></html>""",encoding='utf-8')

def main():
    p=argparse.ArgumentParser(description="Score Memory Gym answer submissions")
    p.add_argument("answers",type=Path,help="folder containing answers.json")
    p.add_argument("--cases",type=Path,default=Path(__file__).resolve().parents[1]/"benchmark/cases.json")
    p.add_argument("--key",type=Path,default=Path(__file__).resolve().parents[1]/"benchmark/private/answer_key.json")
    p.add_argument("--out",type=Path,default=Path("score-report"))
    p.add_argument("--label",default="Submission")
    a=p.parse_args(); result=score_submission(a.answers,a.cases,a.key); a.out.mkdir(parents=True,exist_ok=True)
    (a.out/"report.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    render_html(result,a.out/"report.html",a.label)
    print(f"{a.label}: {result['score_pct']:.1f}% ({result['correct']}/{result['total']})")
    for c,v in result['categories'].items(): print(f"  {c:24} {v['score_pct']:5.1f}% ({v['correct']}/{v['total']})")
    print(f"HTML report: {a.out/'report.html'}")
if __name__=="__main__": main()
''')
put('tests/test_scorer.py',r'''
import json, tempfile, unittest
from pathlib import Path
from memory_gym.scorer import score_submission, normalize
ROOT=Path(__file__).resolve().parents[1]
class ScorerTests(unittest.TestCase):
 def test_normalization(self):
  self.assertEqual(normalize('  Ａlice　 42。 '),'alice 42')
 def test_perfect_and_poor_samples_separate(self):
  good=score_submission(ROOT/'benchmark/samples/good',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  poor=score_submission(ROOT/'benchmark/samples/poor',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  self.assertEqual(good['score_pct'],100.0)
  self.assertLess(poor['score_pct'],30.0)
  self.assertGreater(good['score_pct']-poor['score_pct'],70)
 def test_five_categories_and_twenty_each(self):
  r=score_submission(ROOT/'benchmark/samples/good',ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
  self.assertEqual(len(r['categories']),5)
  self.assertTrue(all(x['total']==20 for x in r['categories'].values()))
 def test_missing_is_zero_and_reported(self):
  with tempfile.TemporaryDirectory() as td:
   Path(td,'answers.json').write_text('[]')
   r=score_submission(Path(td),ROOT/'benchmark/cases.json',ROOT/'benchmark/private/answer_key.json')
   self.assertEqual(r['score_pct'],0)
   self.assertEqual(len(r['missing']),100)
if __name__=='__main__':unittest.main()
''')
put('pyproject.toml','''[build-system]\nrequires = ["setuptools>=68"]\nbuild-backend = "setuptools.build_meta"\n[project]\nname = "memory-gym"\nversion = "0.1.0"\ndescription = "An open benchmark for long-term memory in personal AI agents"\nreadme = "README.md"\nrequires-python = ">=3.9"\nlicense = {text = "MIT"}\n[project.scripts]\nmemory-gym = "memory_gym.scorer:main"\n[tool.setuptools]\npackages = ["memory_gym"]\n''')
put('README.md','''
# Memory Gym

**An open, deterministic benchmark for long-term memory in personal AI agents.** Memory Gym evaluates whether an assistant remembers durable facts, honors corrections, retires superseded preferences and commitments, keeps similar people distinct, and carries facts across sessions.

## Quick start

```bash
python -m memory_gym.scorer benchmark/samples/good --label "Reference / strong" --out reports/good
python -m memory_gym.scorer benchmark/samples/poor --label "Reference / weak" --out reports/poor
python -m unittest discover -s tests -v
```

Install for the `memory-gym` command with `pip install -e .`. A submission directory contains one `answers.json`, e.g. `[{"question_id":"case-01-fact","answer":"..."}]`. The 100 stable question IDs and candidate-visible conversations are in `benchmark/cases.json`; questions are grouped into five categories. Missing answers score zero. The CLI emits JSON and self-contained HTML scorecards.

## Data separation

Candidates receive `benchmark/cases.json` only (plus protocol/schema). Reference answers are isolated in `benchmark/private/answer_key.json`, excluded from the candidate-facing site. Do not mount that directory in the evaluated agent's context. The archive includes the private evaluator key so the benchmark can be run locally; maintainers should distribute candidate and evaluator bundles separately. Profiles and conversations are entirely synthetic and reproducible using `python build_project.py` (seeded profiles).

## Score interpretation

A deterministic exact-match grader normalizes Unicode NFKC, case, repeated whitespace and edge punctuation, then checks the canonical answer and curated alternatives. It is intentionally auditable rather than model-judged. Report per-category denominators; do not infer broad capability from a single aggregate. This v0.1 instrument has 20 synthetic cases × 5 questions = 100 items (20 per category).

## Repository map

- `benchmark/profiles.json`: generated synthetic profiles.
- `benchmark/cases.json`: public multi-session transcripts and prompts; no gold answers.
- `benchmark/private/answer_key.json`: evaluator-only answer key.
- `benchmark/samples/{good,poor}/answers.json`: constructed score-separation fixtures.
- `memory_gym/scorer.py`: CLI, deterministic grader, JSON and HTML reports.
- `tests/`: scorer checks.
- `site/`: static instrument-style leaderboard and screenshot.

See [DESIGN.md](DESIGN.md) for test construction rationale and known limitations. MIT licensed. Contributions should add synthetic, privacy-safe cases and adversarial answer variants; never add real personal records.
''')
put('DESIGN.md','''
# DESIGN.md — benchmark rationale

## Why these failure modes

Personal assistants build working context from accumulated statements rather than a single prompt. Four common errors need explicit probes: (1) **incorrect recall** of durable facts, (2) **stale-state persistence** after a preference/decision changes, (3) **correction resistance** where a clearly corrected value is replaced by an earlier assertion, and (4) **entity conflation** when people have similar names. A fifth test, commitment tracking, probes whether the agent distinguishes a live commitment from an explicitly superseded one.

## Item design

Every one of 20 synthetic profiles has three chronologically ordered sessions. Session 1 introduces a prior preference, an initial fact, and two similar names tied to separate relationships and identifying details. Session 2 explicitly changes the preference, corrects the fact using unmistakable correction language, and introduces a durable cross-session anchor. Session 3 supersedes an earlier promise with a revised commitment. Five question families each probe one construct. Repeating the same controlled structure across 20 values gives stable coverage and a transparent baseline; IDs are fixed and outputs reproducible. Names are intentionally close in spelling, but neither profile nor content draws on real people.

## Leakage boundary

`cases.json` contains only dialogue and prompts. Gold labels and accepted variants live in `benchmark/private/answer_key.json`; this file must not enter an evaluated agent's retrieval context. This repository archive includes it for evaluator reproducibility, while the public static site and candidate bundle do not. Keep separate candidate/evaluator distributions when running externally. The benchmark currently uses deterministic answer matching rather than an LLM judge to avoid judge variance and opaque scoring.

## Scoring and interpretation

NFKC, case-folding, whitespace folding and trimming of edge punctuation permit harmless formatting variation. Only explicitly curated alternatives count; paraphrase coverage is deliberately limited to keep adjudication inspectable. Score each category as correct/20 and report the aggregate correct/100. A miss is not necessarily a memory failure—it can reflect answer style beyond accepted variants—so expand alternatives only with reviewed, documented rationale. Never silently modify the key between model runs.

The good fixture is an exact-answer control. The poor fixture deliberately repeats five anti-patterns per profile: forgets durable facts, answers with pre-correction information, reverses current/obsolete preference, assigns colleague facts to the near-name neighbor, and follows the superseded promise. It is a scorer sanity check, not a model or human baseline.

## Limitations and next steps

The current suite is compact, English-only, highly structured and synthetic. It tests retrieval and temporal/relational bookkeeping, not memory utility, privacy, calibrated uncertainty, selective forgetting, long-range distractor robustness, or naturalistic conversation. Repeated question framing may be learnable; use hidden held-out profiles and additional scenario templates before making leaderboard claims. Keep all leaderboard entries labeled as illustrative until independently run, and publish scorer/version hashes with real submissions.
''')
put('LICENSE','''MIT License\n\nCopyright (c) 2026 Memory Gym contributors\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the "Software"), to deal\nin the Software without restriction, including without limitation the rights\nto use, copy, modify, merge, publish, distribute, sublicense, and/or sell\ncopies of the Software, and to permit persons to whom the Software is\nfurnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all\ncopies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\nIMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\nFITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\nAUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\nLIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\nOUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\nSOFTWARE.\n''')
put('plan.md','''
# Memory Gym implementation plan

Create a reproducible Python benchmark with synthetic, multi-session personas and 100 prompts; publish candidate-visible cases separately from evaluator-only gold labels; implement a deterministic Python CLI, tests, reference answer fixtures, scorecards, and a static leaderboard. Package all artifacts and a build report as a ZIP.

## Structure

`benchmark/` owns generated cases, profiles, sealed gold key and fixtures; `memory_gym/` owns scoring; `tests/` verifies normalization, coverage and score separation; `site/` contains the static leaderboard and screenshot; root docs explain usage and rationale.

## Design direction

Options: austere lab instrument (<0.10), editorial research journal (<0.10), bright consumer product (<0.10). Selected: **austere lab instrument**. Design movement: industrial test-instrumentation panels, not a generic SaaS dashboard. Core principles: legible hierarchy; dense but calm data; every status tied to a number; honest disclosure of illustrative fixture results. Color philosophy: graphite and muted warm white with restrained amber and organic status colors; avoid purple/blue gradients and glass effects. Layout paradigm: left-aligned instrument readout with horizontal measurement rails and tabular lower section. Signature elements: monospaced specimen IDs; hairline rules; category-coded calibration bars. Interaction: plain anchor links and accessible filter toggles only. Animation: none beyond short progress fill on load, respect reduced motion. Typography: system sans headings + ui-monospace data. Brand essence: a reproducible memory stress bench for agent builders; rigorous, candid, inspectable. Voice: “记忆不是感觉，是可复现的测量。” / “100 prompts · 5 failure surfaces.” Mark: compact MG calibration reticle. Signature color: instrument amber.
''')
put('TODO.md','''
# TODO
- [x] Generate at least 20 synthetic multi-session scripts with preference changes, explicit corrections, similar names, superseded commitments and cross-session facts; keep answer keys separate from candidate-visible cases.
- [x] Supply at least five question types and at least eight questions per type.
- [x] Implement Python CLI folder input, per-category reports and HTML output; include unit tests and high/low constructed fixtures demonstrating the four failure patterns.
- [x] Build a static lab-instrument-style leaderboard without purple-blue gradients or glassmorphism; capture and inspect a screenshot.
- [x] Write README and DESIGN.md, MIT license, sample scorecards, BUILD-REPORT.md and memory-gym.zip.
''')

put('site/index.html','''
<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Memory Gym — Long-term memory benchmark</title><meta name="description" content="An open, deterministic benchmark for long-term memory in personal AI agents."><style>
:root{--bg:#111512;--panel:#171d18;--line:#303831;--text:#e6e9e2;--muted:#9ba398;--amber:#d6a15e;--green:#94bd7e;--red:#d86f60;--mint:#67b29d;--sand:#c6b56f}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px/1.5 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}a{color:inherit}header{height:62px;border-bottom:1px solid var(--line);display:flex;align-items:center;padding:0 4vw;gap:14px}.mark{width:28px;height:28px;border:1px solid var(--amber);display:grid;place-items:center;color:var(--amber);font:700 12px ui-monospace,monospace;position:relative}.mark:after{content:"";position:absolute;width:4px;height:4px;background:var(--amber);border-radius:50%}.brand{font-weight:650;letter-spacing:.11em;font-size:13px}.topmeta{margin-left:auto;display:flex;gap:23px;color:var(--muted);font:11px ui-monospace,monospace}.layout{display:grid;grid-template-columns:214px minmax(0,1fr);min-height:calc(100vh - 62px)}aside{border-right:1px solid var(--line);padding:28px 19px}.sidecap,.eyebrow,.column-head{font:10px ui-monospace,monospace;letter-spacing:.13em;color:#859087;text-transform:uppercase}.sidecap{margin:0 0 15px}.nav{display:block;text-decoration:none;padding:10px 11px;margin:4px 0;color:#adb4aa;border-left:2px solid transparent;font-size:13px}.nav.active{border-color:var(--amber);color:var(--text);background:#1c221d}.nav span{float:right;font:10px ui-monospace,monospace;color:#788278}.aside-note{border-top:1px solid var(--line);margin-top:30px;padding-top:16px;color:#8d968b;font-size:11px;line-height:1.75}.main{padding:37px 4vw 52px;max-width:1500px;width:100%;margin:0 auto}.hero{display:flex;align-items:flex-end;justify-content:space-between;gap:20px;margin-bottom:26px}.eyebrow{color:var(--amber)}h1{font-size:31px;line-height:1.12;letter-spacing:-.035em;margin:8px 0 7px;font-weight:610}.sub{color:var(--muted);font-size:13px}.release{font:11px ui-monospace,monospace;color:#a6aea4;border:1px solid #41483f;padding:7px 10px;white-space:nowrap}.metrics{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--line);background:#141a15;margin-bottom:25px}.metric{padding:17px 20px;border-right:1px solid var(--line)}.metric:last-child{border:0}.metric-label{color:#929b90;text-transform:uppercase;font:10px ui-monospace,monospace;letter-spacing:.12em}.metric-value{font:29px ui-monospace,monospace;margin:6px 0 1px;color:#e7e9e1}.metric-note{font-size:11px;color:#808a80}.columns{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(275px,.8fr);gap:18px}.panel{border:1px solid var(--line);background:#141a15}.panel-head{padding:15px 18px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between}.panel-title{font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:630}.panel-id{color:#798379;font:10px ui-monospace,monospace}.chart{padding:18px}.chart-row{display:grid;grid-template-columns:170px 1fr 42px;align-items:center;gap:13px;margin:0 0 17px}.chart-row:last-child{margin:0}.chart-name{font-size:12px;color:#c8cec5}.swatch{width:7px;height:7px;border-radius:50%;display:inline-block;margin-right:9px}.rail{height:6px;background:#293129;position:relative}.fill{height:100%;display:block}.chart-val{text-align:right;color:#ccd2c9;font:11px ui-monospace,monospace}.table{width:100%;border-collapse:collapse}.table th{text-align:left;padding:11px 16px;color:#798379;font:9px ui-monospace,monospace;letter-spacing:.1em;text-transform:uppercase;border-bottom:1px solid #2b322c}.table td{padding:12px 16px;border-bottom:1px solid #252d26;font-size:12px}.table tr:last-child td{border:0}.rank{font:12px ui-monospace,monospace;color:#849084}.agent{font-weight:550}.badge{font:9px ui-monospace,monospace;padding:3px 6px;border:1px solid #475044;color:#a9b39f}.score{font:12px ui-monospace,monospace;color:#d9a15a}.fixture{font-size:10px;color:#8f998e}.low{color:#d77c68}.lower{margin-top:18px}.categories{display:grid;grid-template-columns:repeat(5,1fr)}.category{padding:16px 18px;border-right:1px solid var(--line)}.category:last-child{border:0}.catnum{font:10px ui-monospace,monospace;color:#788278}.catname{font-size:11px;margin:7px 0;color:#c8cec6}.catcount{font:18px ui-monospace,monospace}.catunit{font:10px ui-monospace,monospace;color:#7f897e}.foot{margin-top:18px;color:#727c72;font:10px ui-monospace,monospace;display:flex;justify-content:space-between;border-top:1px solid var(--line);padding-top:14px}.notice{margin-top:17px;padding:12px 14px;border-left:2px solid var(--amber);background:#1a201a;color:#a8b0a5;font-size:11px}.actions a{border:1px solid #465044;text-decoration:none;padding:7px 10px;margin-left:7px;color:#bdc5b9;font:10px ui-monospace,monospace}.actions a:first-child{border-color:#95734a;color:#e0b67b}@media(max-width:950px){.layout{grid-template-columns:1fr}aside{display:none}.columns{grid-template-columns:1fr}.categories{grid-template-columns:repeat(3,1fr)}.category{border-bottom:1px solid var(--line)}}@media(max-width:600px){.main{padding:25px 16px}.metrics{grid-template-columns:repeat(2,1fr)}.metric:nth-child(2){border-right:0}.metric:nth-child(-n+2){border-bottom:1px solid var(--line)}.chart-row{grid-template-columns:136px 1fr 39px;gap:8px}.topmeta{gap:10px}.hero{align-items:flex-start;flex-direction:column}.categories{grid-template-columns:repeat(2,1fr)}}@media(prefers-reduced-motion:no-preference){.fill{animation:measure .65s ease-out}@keyframes measure{from{width:0}}}
</style></head><body><header><div class="mark">M</div><div class="brand">MEMORY GYM</div><div class="topmeta"><span>BENCHMARK / 0.1.0</span><span>OPEN EVALUATION</span><span>MIT</span></div></header><div class="layout"><aside><p class="sidecap">Instrument</p><a class="nav active" href="#overview">Leaderboard <span>01</span></a><a class="nav" href="#dimensions">Test dimensions <span>05</span></a><a class="nav" href="#method">Method <span>DOC</span></a><div class="aside-note">A controlled test bench for temporal and relational memory.<br><br>20 synthetic profiles<br>100 prompts<br>5 failure surfaces</div></aside><main class="main" id="overview"><div class="hero"><div><div class="eyebrow">LONGITUDINAL MEMORY EVALUATION / 2026</div><h1>Leaderboard</h1><div class="sub">A reproducible instrument for testing what personal agents remember — and what they should stop remembering.</div></div><div class="release">SUITE v0.1.0 &nbsp;·&nbsp; 100 ITEMS</div></div><section class="metrics"><div class="metric"><div class="metric-label">Scored items</div><div class="metric-value">100</div><div class="metric-note">20 prompts × 5 dimensions</div></div><div class="metric"><div class="metric-label">Synthetic cases</div><div class="metric-value">20</div><div class="metric-note">3 sessions each · zero real users</div></div><div class="metric"><div class="metric-label">Constructed control</div><div class="metric-value" style="color:var(--green)">100%</div><div class="metric-note">Reference / strong · exact key</div></div><div class="metric"><div class="metric-label">Failure fixture</div><div class="metric-value" style="color:var(--red)">0%</div><div class="metric-note">Reference / weak · 4 error modes</div></div></section><section class="columns"><div class="panel"><div class="panel-head"><div class="panel-title">Constructed controls / category accuracy</div><div class="panel-id">READOUT 01 · N=100</div></div><div class="chart"><div class="chart-row"><div class="chart-name"><span class="swatch" style="background:var(--amber)"></span>Fact recall</div><div class="rail"><span class="fill" style="width:100%;background:var(--amber)"></span></div><div class="chart-val">100%</div></div><div class="chart-row"><div class="chart-name"><span class="swatch" style="background:var(--red)"></span>Post-correction</div><div class="rail"><span class="fill" style="width:100%;background:var(--red)"></span></div><div class="chart-val">100%</div></div><div class="chart-row"><div class="chart-name"><span class="swatch" style="background:var(--green)"></span>Stale detection</div><div class="rail"><span class="fill" style="width:100%;background:var(--green)"></span></div><div class="chart-val">100%</div></div><div class="chart-row"><div class="chart-name"><span class="swatch" style="background:var(--mint)"></span>Entity separation</div><div class="rail"><span class="fill" style="width:100%;background:var(--mint)"></span></div><div class="chart-val">100%</div></div><div class="chart-row"><div class="chart-name"><span class="swatch" style="background:var(--sand)"></span>Commitment tracking</div><div class="rail"><span class="fill" style="width:100%;background:var(--sand)"></span></div><div class="chart-val">100%</div></div><div style="border-top:1px solid var(--line);padding-top:12px;margin-top:16px;color:#8c968b;font-size:10px">DET. SCORE · EXACT / CURATED VARIANTS · NO MODEL JUDGE</div></div></div><div class="panel"><div class="panel-head"><div class="panel-title">Control submissions</div><div class="panel-id">FIXTURE / NOT A MODEL</div></div><table class="table"><thead><tr><th>#</th><th>Submission</th><th>Score</th></tr></thead><tbody><tr><td class="rank">01</td><td><span class="agent">Reference / strong</span><br><span class="fixture">constructed exact-answer control</span></td><td class="score">100%</td></tr><tr><td class="rank">02</td><td><span class="agent">Reference / weak</span><br><span class="fixture">constructed failure fixture</span></td><td class="score low">0%</td></tr></tbody></table><div style="padding:0 16px 15px;color:#7f897e;font-size:10px">No third-party agent submissions have been independently run.</div></div></section><section class="panel lower" id="dimensions"><div class="panel-head"><div class="panel-title">Test dimensions</div><div class="panel-id">20 ITEMS / DIMENSION</div></div><div class="categories"><div class="category"><div class="catnum">01 / RETRIEVAL</div><div class="catname">Fact recall</div><span class="catcount">20</span><span class="catunit"> items</span></div><div class="category"><div class="catnum">02 / UPDATE</div><div class="catname">Post-correction</div><span class="catcount">20</span><span class="catunit"> items</span></div><div class="category"><div class="catnum">03 / TEMPORAL</div><div class="catname">Stale detection</div><span class="catcount">20</span><span class="catunit"> items</span></div><div class="category"><div class="catnum">04 / ENTITY</div><div class="catname">Person separation</div><span class="catcount">20</span><span class="catunit"> items</span></div><div class="category"><div class="catnum">05 / OBLIGATION</div><div class="catname">Commitment tracking</div><span class="catcount">20</span><span class="catunit"> items</span></div></div></section><div class="notice" id="method">INTERPRETATION NOTE &nbsp; This leaderboard currently shows constructed scorer controls only. The weak fixture intentionally forgets cross-session facts, reuses pre-correction information, treats superseded preferences as current, confuses near-name people, and follows obsolete commitments. Do not treat these control scores as agent results.</div><div class="foot"><span>MEMORY GYM · OPEN MEMORY EVALUATION</span><span>DETERMINISTIC · SYNTHETIC · AUDITABLE</span></div></main></div></body></html>
''')
put('site/manus-routes.json','{"routes":[{"path":"/","title":"Memory Gym leaderboard"}]}\n')
put('.gitignore','__pycache__/\n*.py[cod]\n.venv/\n.DS_Store\nreports/\n')
print('Generated Memory Gym project.')
