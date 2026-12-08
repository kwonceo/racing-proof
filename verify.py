# -*- coding: utf-8 -*-
import sys, json, hashlib, io
day = sys.argv[1]
commits = {}
for l in io.open(day + "/commits.txt", encoding="utf-8"):
    p = l.rstrip("\n").split("\t")
    if len(p) == 4:
        commits[p[3]] = p
ok = bad = miss = 0
for l in io.open(day + "/reveals.jsonl", encoding="utf-8"):
    r = json.loads(l)
    h = hashlib.sha256("|".join([r["sentAt"], r["raceKey"], r["phase"], r["text"], r["nonce"]]).encode("utf-8")).hexdigest()
    if h != r["sha256"]:
        bad += 1; print("불일치", r["raceKey"], r["sentAt"])
    elif h not in commits:
        miss += 1; print("지문 줄 없음", r["raceKey"], r["sentAt"])
    else:
        ok += 1
print("일치 %d · 불일치 %d · 지문 없음 %d · 아직 미공개 %d" % (ok, bad, miss, len(commits) - ok))
