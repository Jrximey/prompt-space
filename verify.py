#!/usr/bin/env python3
"""提示词空间静态版数据完整性自检。"""
import collections, json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(os.path.join(here, "data.json"), encoding="utf-8"))
prompts = json.load(open(os.path.join(here, "prompts.json"), encoding="utf-8"))
groups = collections.Counter(i["grp"] for i in items)
checks = [
    ("总数", len(items), 867),
    ("网站", groups["sites"], 372),
    ("应用", groups["apps"], 43),
    ("区块", groups["sections"], 141),
    ("动态背景", groups["backgrounds"], 311),
    ("提示词正文", len(prompts), 721),
    ("hasPrompt 标记", sum(1 for i in items if i["hasPrompt"]), 721),
    ("带动态预览", sum(1 for i in items if i["preview"]), 677),
    ("可下载原视频", sum(1 for i in items if i["original"]), 210),
    ("无视频背景", sum(1 for i in items if i["grp"] == "backgrounds" and not i["original"]), 101),
    ("Release 原视频链接", sum(1 for i in items if "releases/download/videos-v1/" in i["original"]
                              and "preview-" not in i["original"]), 165),
    ("Release 预览链接", sum(1 for i in items if "releases/download/videos-v1/preview-" in i["preview"]), 165),
    ("唯一 ID", len({i["id"] for i in items}), 867),
]
ok = True
for name, got, want in checks:
    mark = "OK " if got == want else "FAIL"
    if got != want:
        ok = False
    print(f"[{mark}] {name}: {got}（期望 {want}）")
total = sum(os.path.getsize(os.path.join(here, f)) for f in os.listdir(here))
print(f"目录总体积: {total} 字节（{total/1024/1024:.2f} MB，上限 16 MB）")
if total > 16 * 1024 * 1024:
    ok = False
print("全部通过" if ok else "有项目未通过")
sys.exit(0 if ok else 1)
