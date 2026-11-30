#!/usr/bin/env python3
"""Rebuild the progress table in README.md from events.json.

Run it after editing events.json:  python3 scripts/build_readme.py
(A GitHub Action also runs it on every push that changes events.json.)
"""
import datetime as dt
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, END = "<!-- progress:start -->", "<!-- progress:end -->"


def fmt_date(s):
    d = dt.date.fromisoformat(s)
    return d.strftime("%b ") + str(d.day) + (f", {d.year}" if d.year != 2026 else "")


def when(s):
    t = s["type"]
    if t == "daily":
        first = dt.date.fromisoformat(s["start"])
        last = first + dt.timedelta(days=s["count"] - 1)
        return f"{fmt_date(first.isoformat())} – {fmt_date(last.isoformat())}"
    if t == "dates":
        return ", ".join(fmt_date(d) for d in s["dates"])
    a = fmt_date(s["start"]) if s.get("start") else "Open now"
    b = fmt_date(s["end"]) if s.get("end") else "end not confirmed"
    return f"{a} – {b}"


def release(s):
    if s["type"] == "window":
        return s.get("start_time") or "—"
    return s.get("time") or "not stated"


def total(s):
    return {"daily": lambda: s["count"], "dates": lambda: len(s["dates"])}.get(s["type"], lambda: 1)()


def main():
    data = json.loads((ROOT / "events.json").read_text())
    cats = data["categories"]
    rows = [
        "| Event | Category | Dates (WIB) | Release (WIB) | Progress | Status |",
        "|---|---|---|---|---|---|",
    ]
    all_done = all_total = 0
    for e in data["events"]:
        s = e["schedule"]
        n, d = total(s), len(set(e.get("done", [])))
        all_done, all_total = all_done + d, all_total + n
        status = "✅" if d >= n else ("🟨" if d else "☐")
        name = f"[{e['name']}]({e['url']})" + (" *" if e.get("assumed") else "")
        rows.append(
            f"| {name} | {cats[e['category']]} | {when(s)} | {release(s)} | "
            f"[{d}/{n}]({e['id']}/) | {status} |"
        )
    finished = sum(1 for e in data["events"] if len(set(e.get("done", []))) >= total(e["schedule"]))
    summary = f"**{all_done}/{all_total}** days done · **{finished}/{len(data['events'])}** events finished"
    block = "\n".join([START, summary, "", *rows, "", "\\* Dates or day count assumed from last year's pattern.", END])
    readme = (ROOT / "README.md").read_text()
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, readme, flags=re.S)
    if new != readme:
        (ROOT / "README.md").write_text(new)
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
