"""离线复核题面、逐项评分与 Q06 径向投影。仅依赖 Python 3 标准库，不调用模型。"""
import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROUNDS = {"Q01": 1, "Q02": 2, "Q03": 1, "Q04": 1, "Q05": 1, "Q06": 3}
TOTALS = {"DS": 49, "B": 53, "C": 57, "D": 57}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def questions(folder):
    turns = {f"{q}/{q}_R{i}" for q, n in ROUNDS.items() for i in range(1, n + 1)}
    figures = turns - {"Q02/Q02_R2", "Q06/Q06_R2"}
    for suffix, expected in [(".txt", turns), (".png", figures)]:
        found = {f.relative_to(folder).with_suffix("").as_posix() for f in folder.rglob("*" + suffix)}
        check(found == expected, f"{suffix} 轮次不符 {sorted(found ^ expected)}")
        for name in sorted(found):
            path = folder / (name + suffix)
            if suffix == ".txt":
                check(path.read_text(encoding="utf-8-sig").strip(), f"题面为空 {name}")
            else:
                with path.open("rb") as fp:
                    check(fp.read(8) == b"\x89PNG\r\n\x1a\n", f"PNG 文件头异常 {name}")
    print(f"{len(ROUNDS)} 题，{len(turns)} 轮，{len(figures)} 张图")


def scores(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    check(data.keys() == TOTALS.keys(), "模型编号不符")
    print("模型", *ROUNDS, "总分", sep="\t")
    for model, expected in TOTALS.items():
        answers = data[model]
        check(answers.keys() == ROUNDS.keys(), f"{model} 题号不符")
        points = []
        for q, n in ROUNDS.items():
            bits = answers[q]["scores"]
            check(re.fullmatch("[01]{10}", bits), f"{model} {q} 应含 10 个二元评分项")
            check(set(answers[q]["rounds"]) == {f"R{i}" for i in range(1, n + 1)},
                  f"{model} {q} 作答轮次不符")
            points.append(bits.count("1"))
        print(model, *points, sum(points), sep="\t")
        check(sum(points) == expected, f"{model} 总分与归档不符")


def responses(path):
    with path.open(encoding="utf-8-sig", newline="") as fp:
        rows = list(csv.DictReader(fp))
    expected = {(m, f"{q}_R{i}") for m in TOTALS for q, n in ROUNDS.items() for i in range(1, n+1)}
    check(len(rows) == len(expected) and {(r["model"], r["turn"]) for r in rows} == expected,
          "作答轮次与题目不匹配")
    for row in rows:
        path_to_text = path.parent / "answers" / row["model"] / (row["turn"] + ".txt")
        digest = hashlib.sha256(path_to_text.read_bytes()).hexdigest()
        check(digest == row["sha256"], f"原答文件与逐轮存档不符 {path_to_text.name}")
    print(f"{len(rows)} 份逐轮作答均与存档一致")


def projection(path):
    with path.open(encoding="utf-8-sig", newline="") as fp:
        edges = [row for row in csv.DictReader(fp) if row["题号"] == "Q06"]
    angles = {}
    for row in edges:
        if row["关系"] == "球面初始方位":
            deg = re.search(r"β = ([\d.]+)°", row["条件或数值"]).group(1)
            angles[row["头节点"][0]] = math.radians(float(deg))
    # 甲在题图中的 R* 被人为反号。这里核验未翻转的 R，包括第二轮被遮挡的点。
    seen = set()
    for row in edges:
        if row["关系"] not in {"第一轮还原", "第二轮留验"}:
            continue
        label = row["尾节点"]
        beta = angles[label[0]]
        fields = row["条件或数值"].replace("−", "-")
        north, east, radial = map(float, re.findall(r"(?:N|E|R) [=≈] ([+-]?\d+\.\d+)", fields))
        value = -north * math.cos(beta) - east * math.sin(beta)
        check(abs(value - radial) < 2e-5, f"{label} 投影不符 {value} 与 {radial}")
        print(f"Q06 {label}  R = {value:+.5f}")
        seen.add(label)
    expected = {f"{tag} · {t} 秒" for tag in "甲乙" for t in ("0.20", "0.30")}
    check(seen == expected | {"甲 · 0.50 秒"}, "Q06 样点不完整")


if __name__ == "__main__":
    questions(ROOT / "questions")
    scores(ROOT / "results" / "scores.json")
    responses(ROOT / "results" / "answers_sha256.csv")
    projection(ROOT / "evidence" / "edges.csv")
    print("校验通过")
