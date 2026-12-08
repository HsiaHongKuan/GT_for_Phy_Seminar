#!/usr/bin/env python3
"""Generate RFC 5545 iCalendar (.ics), CALENDAR.md, and optional session scaffolds
from calendar/schedule.json using only the Python standard library.

Usage:
    python3 scripts/generate_calendar.py
    python3 scripts/generate_calendar.py --scaffold-sessions
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEDULE_PATH = REPO_ROOT / "calendar" / "schedule.json"
ICS_PATH = REPO_ROOT / "calendar" / "seminar-spring-2027.ics"
CALENDAR_MD_PATH = REPO_ROOT / "calendar" / "CALENDAR.md"


def parse_utc_offset(offset_str: str) -> dt.timezone:
    """Parse an offset string like '+08:00' or '-05:00' into a datetime.timezone."""
    sign = 1 if offset_str[0] == "+" else -1
    hours, minutes = map(int, offset_str[1:].split(":"))
    return dt.timezone(dt.timedelta(hours=sign * hours, minutes=sign * minutes))


def ics_escape(text: str) -> str:
    """Escape TEXT values per RFC 5545 Section 3.3.11."""
    return (
        text.replace("\\", "\\\\")
        .replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\n", "\\n")
        .replace(";", "\\;")
        .replace(",", "\\,")
    )


def fold_ics_line(line: str, limit: int = 75) -> str:
    """Fold a content line at <= 75 UTF-8 octets per RFC 5545 Section 3.1."""
    raw = line.encode("utf-8")
    if len(raw) <= limit:
        return line

    chunks: list[str] = []
    current = ""
    current_bytes = 0
    max_bytes = limit

    for ch in line:
        ch_bytes = len(ch.encode("utf-8"))
        if current_bytes + ch_bytes > max_bytes:
            chunks.append(current)
            current = " " + ch
            current_bytes = 1 + ch_bytes
            max_bytes = limit
        else:
            current += ch
            current_bytes += ch_bytes

    if current:
        chunks.append(current)

    return "\r\n".join(chunks)


def build_ics(schedule: dict) -> str:
    tz = parse_utc_offset(schedule["utc_offset"])
    uid_domain = schedule.get("uid_domain", "modern-group-theory-seminar.local")
    seminar_title = schedule["seminar_title"]
    term = schedule["term"]
    # Deterministic DTSTAMP derived from first session date (or fixed release stamp)
    first_date = dt.date.fromisoformat(schedule["sessions"][0]["date"])
    dtstamp = dt.datetime(first_date.year, 1, 1, 0, 0, 0, tzinfo=dt.timezone.utc).strftime(
        "%Y%m%dT%H%M%SZ"
    )

    lines: list[str] = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Modern Group Theory in Physics Seminar//Spring 2027//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{ics_escape(f'{seminar_title} ({term})')}",
        f"X-WR-CALDESC:{ics_escape(schedule['subtitle'])}",
    ]

    for s in schedule["sessions"]:
        week = s["week"]
        session_date = dt.date.fromisoformat(s["date"])
        sh, sm = map(int, s["start_time"].split(":"))
        eh, em = map(int, s["end_time"].split(":"))

        start_local = dt.datetime(
            session_date.year, session_date.month, session_date.day, sh, sm, tzinfo=tz
        )
        end_local = dt.datetime(
            session_date.year, session_date.month, session_date.day, eh, em, tzinfo=tz
        )
        start_utc = start_local.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        end_utc = end_local.astimezone(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")

        location = s.get("location") or schedule.get("default_location", "TBD")
        if location == "TBD":
            location = schedule.get("default_location", "TBD")

        summary = f"[Group Theory Seminar W{week:02d}] {s['title']}"
        readings_block = "\n".join(f"- {r}" for r in s.get("readings", []))
        description = (
            f"{seminar_title} ({term})\n"
            f"Part: {s['part']}\n"
            f"Track: {s['track']}\n"
            f"Format: {s['format']}\n"
            f"Speaker: {s['speaker']}\n\n"
            f"Overview:\n{s['summary']}\n\n"
            f"Core Readings:\n{readings_block}\n\n"
            f"Materials folder: {s['folder']}"
        )

        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:mgt-seminar-spring2027-week{week:02d}@{uid_domain}",
                f"DTSTAMP:{dtstamp}",
                f"DTSTART:{start_utc}",
                f"DTEND:{end_utc}",
                f"SUMMARY:{ics_escape(summary)}",
                f"LOCATION:{ics_escape(location)}",
                f"CATEGORIES:{ics_escape(s['track'])}",
                f"DESCRIPTION:{ics_escape(description)}",
                "STATUS:CONFIRMED",
                "BEGIN:VALARM",
                "TRIGGER:-PT30M",
                "ACTION:DISPLAY",
                f"DESCRIPTION:{ics_escape(f'Reminder: {summary} starts in 30 minutes')}",
                "END:VALARM",
                "END:VEVENT",
            ]
        )

    lines.append("END:VCALENDAR")
    folded = [fold_ics_line(line) for line in lines]
    return "\r\n".join(folded) + "\r\n"


def build_calendar_md(schedule: dict) -> str:
    tz_label = schedule["timezone_label"]
    out: list[str] = [
        f"# Seminar Calendar — {schedule['seminar_title']} ({schedule['term']})",
        "",
        "<!-- Auto-generated from calendar/schedule.json by scripts/generate_calendar.py -->",
        "",
        f"- **Meeting Time:** {schedule['default_day']}s, "
        f"{schedule['default_start_time']}–{schedule['default_end_time']} ({tz_label})",
        f"- **Location:** {schedule['default_location']}",
        f"- **Dates:** {schedule['sessions'][0]['date']} to {schedule['sessions'][-1]['date']} "
        f"({len(schedule['sessions'])} weekly sessions)",
        "- **iCalendar Feed / Import:** [`seminar-spring-2027.ics`](seminar-spring-2027.ics)",
        "",
        "---",
        "",
        "## Full Semester Schedule",
        "",
    ]

    current_part = None
    for s in schedule["sessions"]:
        if s["part"] != current_part:
            current_part = s["part"]
            out.extend(
                [
                    f"### {current_part}",
                    "",
                    "| Week | Date | Time | Track | Format | Topic | Speaker | Session |",
                    "| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
                ]
            )
        d = dt.date.fromisoformat(s["date"])
        date_label = f"{s['date']} ({d.strftime('%a')})"
        time_label = f"{s['start_time']}–{s['end_time']}"
        rel_link = f"../{s['folder']}/README.md"
        out.append(
            f"| {s['week']:02d} | {date_label} | {time_label} | {s['track']} | "
            f"{s['format']} | {s['title']} | {s['speaker']} | [Notes & Prep]({rel_link}) |"
        )
        # Add blank line after last session of a part
        idx = schedule["sessions"].index(s)
        is_last_in_part = (
            idx == len(schedule["sessions"]) - 1
            or schedule["sessions"][idx + 1]["part"] != current_part
        )
        if is_last_in_part:
            out.append("")

    out.extend(
        [
            "---",
            "",
            "## Organizer & Speaker Milestones",
            "",
            "| Date | Milestone |",
            "| :--- | :--- |",
            "| 2027-02-19 | Circulate seminar announcement, `.ics` invite, and Week 1 prep reading |",
            "| 2027-02-26 | **Kickoff (Week 1):** Foundational lectures begin; confirm Part II discussants |",
            "| 2027-03-26 | **End of Part I (Week 5):** Lock in speaker sign-ups for Part III (Weeks 11–14) |",
            "| 2027-04-02 | **Part II Begins (Week 6):** Hybrid mini-lectures + paper walkthroughs |",
            "| 2027-04-23 | **Paper Proposals Due:** Final paper selections posted for Weeks 11–14 |",
            "| 2027-05-07 | **Part III Begins (Week 11):** Participant-led research frontier talks |",
            "| 2027-05-28 | **Wrap-Up (Week 14):** Generalized symmetries & next-semester topic planning |",
            "",
            "---",
            "",
            "## Updating This Calendar",
            "",
            "Edit [`calendar/schedule.json`](schedule.json) to adjust dates, times, timezone (`utc_offset`),",
            "room details, or speakers, then regenerate both this file and `seminar-spring-2027.ics`:",
            "",
            "```bash",
            "python3 scripts/generate_calendar.py",
            "```",
            "",
        ]
    )
    return "\n".join(out)


def build_session_readme(s: dict, schedule: dict) -> str:
    d = dt.date.fromisoformat(s["date"])
    tz_label = schedule["timezone_label"]
    math_list = "\n".join(f"- {m}" for m in s.get("math_topics", []))
    phys_list = "\n".join(f"- {p}" for p in s.get("physics_apps", []))
    q_list = "\n".join(f"{i}. {q}" for i, q in enumerate(s.get("guiding_questions", []), 1))
    r_list = "\n".join(f"- {r}" for r in s.get("readings", []))

    return f"""# Week {s['week']:02d}: {s['title']}

- **Date & Time:** {s['date']} ({d.strftime('%A')}), {s['start_time']}–{s['end_time']} ({tz_label})
- **Part:** {s['part']}
- **Track:** {s['track']}
- **Format:** {s['format']}
- **Speaker:** {s['speaker']}

---

## Overview

{s['summary']}

## Key Mathematical Machinery

{math_list}

## Physics Applications (Quantum Many-Body & Quantum Information)

{phys_list}

## Guiding Discussion Questions

{q_list}

## Core Readings

{r_list}

## Session Materials

- **Slides:** *(upload `slides.pdf` here)*
- **Notes:** *(upload `notes.tex` / `notes.pdf` or `notes.md` here — see [`../_template/notes-template.tex`](../_template/notes-template.tex))*
- **Code / Notebooks:** *(optional `code/` directory)*
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate seminar calendar files from schedule.json.")
    parser.add_argument(
        "--scaffold-sessions",
        action="store_true",
        help="Create missing sessions/week-XX-.../README.md files from schedule.json (does not overwrite existing files).",
    )
    args = parser.parse_args()

    schedule = json.loads(SCHEDULE_PATH.read_text(encoding="utf-8"))

    ics_content = build_ics(schedule)
    ICS_PATH.write_bytes(ics_content.encode("utf-8"))
    print(f"Wrote {ICS_PATH.relative_to(REPO_ROOT)} ({len(schedule['sessions'])} events)")

    md_content = build_calendar_md(schedule)
    CALENDAR_MD_PATH.write_text(md_content, encoding="utf-8")
    print(f"Wrote {CALENDAR_MD_PATH.relative_to(REPO_ROOT)}")

    if args.scaffold_sessions:
        created = 0
        for s in schedule["sessions"]:
            session_dir = REPO_ROOT / s["folder"]
            session_dir.mkdir(parents=True, exist_ok=True)
            readme = session_dir / "README.md"
            if not readme.exists():
                readme.write_text(build_session_readme(s, schedule), encoding="utf-8")
                created += 1
        print(f"Scaffolded {created} session README(s)")


if __name__ == "__main__":
    main()
