#!/usr/bin/env python3
"""间隔复习提醒：记录学过的主题，按第 2 天、第 7 天、第 30 天提醒自测。

用法:
    python review_reminder.py add "ROS 2 节点与话题"
    python review_reminder.py list
    python review_reminder.py due
    python review_reminder.py done 1        # 答对但吃力
    python review_reminder.py done 1 easy   # 轻松答对，拉长间隔
    python review_reminder.py done 1 fail   # 没答上来，2 天后重来
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

DATA_FILE = Path(__file__).with_name("reviews.json")
INTERVALS = [2, 7, 30]  # 第 2 天、第 7 天、第 30 天复习


def load():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save(items):
    DATA_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")


def add(topic):
    items = load()
    today = date.today()
    items.append({
        "topic": topic,
        "learned": today.isoformat(),
        "reviews": [(today + timedelta(days=d)).isoformat() for d in INTERVALS],
        "done": [],
    })
    save(items)
    print(f"已记录：{topic}，复习日期：{', '.join(items[-1]['reviews'])}")


def list_all():
    items = load()
    if not items:
        print("还没有记录，用 add 添加第一个主题。")
        return
    for i, item in enumerate(items, 1):
        pending = [d for d in item["reviews"] if d not in item["done"]]
        print(f"{i}. {item['topic']}（学于 {item['learned']}，待复习：{', '.join(pending) or '无'}）")


def due():
    today = date.today().isoformat()
    found = False
    for i, item in enumerate(load(), 1):
        for d in item["reviews"]:
            if d <= today and d not in item["done"]:
                print(f"该复习了：{i}. {item['topic']}（原定 {d}）——先自测，再看笔记对答案。")
                found = True
    if not found:
        print("今天没有到期的复习。")


def done(index, grade="hard"):
    """标记一次复习完成，并按回忆质量调整下一次间隔（SM-2 lite）。

    grade: easy=轻松答对，下次间隔约 x2.5；hard=答对但吃力，保持计划；
    fail=没答上来，2 天后重来。
    """
    items = load()
    item = items[index - 1]
    today = date.today()
    pending = [d for d in item["reviews"] if d not in item["done"]]
    if not pending:
        print("这个主题已经全部复习完了。")
        return
    item["done"].append(pending[0])
    item.setdefault("grades", []).append({"date": today.isoformat(), "grade": grade})
    rest = [d for d in item["reviews"] if d not in item["done"]]
    if grade == "fail":
        nxt = (today + timedelta(days=2)).isoformat()
        item["reviews"] = sorted(item["done"] + [nxt] + rest)
        print(f"没关系，先补弱点：{item['topic']} 已安排 {nxt} 再测。")
    elif grade == "easy" and rest:
        gap = (date.fromisoformat(rest[0]) - today).days
        nxt = (today + timedelta(days=max(gap, round(gap * 2.5)))).isoformat()
        item["reviews"] = sorted(item["done"] + [nxt] + rest[1:])
        print(f"轻松答对，下次间隔拉长：{item['topic']} 下次 {nxt}。")
    else:
        print(f"完成一次复习：{item['topic']}（{pending[0]}，实际 {today.isoformat()}）")
    save(items)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
    elif args[0] == "add" and len(args) > 1:
        add(" ".join(args[1:]))
    elif args[0] == "list":
        list_all()
    elif args[0] == "due":
        due()
    elif args[0] == "done" and len(args) > 1:
        done(int(args[1]), args[2] if len(args) > 2 else "hard")
    else:
        print(__doc__)
