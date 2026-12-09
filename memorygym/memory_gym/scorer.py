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
