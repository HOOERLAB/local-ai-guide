#!/usr/bin/env python3
"""刷新 models.json 的 Hugging Face 公开数据（下载量 / 最近更新 / Q4_K_M 文件大小）。

用法：python3 update_models.py
说明：模型清单为人工精选（见 models.json 的 repo 字段）；本脚本只刷新公开数据，
不自动增删模型，也不承诺自动周更——需要更新时手动运行，或自行挂到 CI 定时任务。
拉取失败的模型保留旧值；全部失败时不改 updated 日期。
"""
import datetime
import json
import os
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "models.json")
HKT = datetime.timezone(datetime.timedelta(hours=8))


def fetch(repo):
    url = f"https://huggingface.co/api/models/{repo}?blobs=true"
    req = urllib.request.Request(url, headers={"User-Agent": "HOOERLAB-local-ai-guide"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    ok = 0
    for m in data["models"]:
        try:
            info = fetch(m["repo"])
        except Exception as e:  # 拉不到就保留旧值，不编数字
            print(f"skip {m['repo']}: {e}")
            continue
        m["downloads"] = info.get("downloads")
        m["last_modified"] = (info.get("lastModified") or "")[:10]
        for s in info.get("siblings", []):
            if "Q4_K_M" in s.get("rfilename", "") and s.get("size"):
                m["q4_k_m_gb"] = round(s["size"] / 1e9, 2)
                m["download_url"] = (
                    f"https://huggingface.co/{m['repo']}/resolve/main/{s['rfilename']}"
                )
                break
        ok += 1
        print(f"ok {m['repo']}: downloads={m['downloads']} updated={m['last_modified']}")
    if ok:
        data["updated"] = datetime.datetime.now(HKT).strftime("%Y-%m-%d")
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"refreshed {ok}/{len(data['models'])} models, updated={data['updated']} (UTC+8)")


if __name__ == "__main__":
    main()
