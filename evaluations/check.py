"""Check the public review series. The private source comparison is optional."""

import argparse
from collections import Counter
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from html import escape
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCE = "af53a565c0318474504983607ccdccd3f0c0b3aee3a40293a9e1cf96fe1240e8"


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compare_public_records(decisions, reports):
    records = HERE.parent / "experiments"
    referee = (records / "ref.md").read_text(encoding="utf-8")
    operations = (records / "ops.md").read_text(encoding="utf-8")
    verdicts = re.findall(r"\[REF\]\s+(\d+)\s+(GAP|FAIL|PASSED)\b", referee)
    require(verdicts == [(r["decision"], r["verdict"]) for r in decisions],
            "Public referee record and decision series disagree")
    headings = re.findall(r"Check (\d+)(?:, final)? · (\d+:\d+) PM PST", operations)
    reports_by_time = [(n, datetime.strptime(hour + " PM", "%I:%M %p").strftime("%H:%M"))
                       for n, hour in headings]
    require(reports_by_time == [(r["check"], r["time_pst"]) for r in reports],
            "Public operations record and time series disagree")
    totals = re.findall(r"Headline: (?:all )?(\d+) (?:of 51|chapters have passed)", operations)
    require(totals == [r["chapters_passed"] for r in reports], "Chapter counts disagree")


def compare_source(path, decisions, reports, people):
    """Read selected headings locally. Never export the surrounding text."""
    from pypdfium2 import PdfDocument

    require(sha256(path.read_bytes()).hexdigest() == SOURCE, "Different transcript")
    document = PdfDocument(str(path))

    def text(number):
        page = document[number - 1]
        body = page.get_textpage()
        line = " ".join(body.get_text_bounded().split())
        body.close()
        page.close()
        return line

    try:
        require(len(document) == 1082, "Unexpected page count")
        headings = [(str(i), n, status) for i in range(217, 229)
                    for n, status in re.findall(r"\[REF\] (\d+) (GAP|FAIL|PASSED)", text(i))]
        require(headings == [(r["transcript_page"], r["decision"], r["verdict"])
                            for r in decisions], "Decision heading mismatch")
        labels = sorted((group, int(n), str(i)) for group, prefix, pages in
                        (("A", "OAI", range(5, 9)), ("B", "CAT", [97])) for i in pages
                        for n in re.findall(r"\[" + prefix + r"-(\d+)\] (?:I claim|Claim)", text(i)))
        require(labels == [(r["group"], int(r["subagent"]), r["transcript_page"])
                           for r in people], "Assignment heading mismatch")
        snapshots = []
        for i in range(1047, 1083):
            pattern = (r"Check (\d+)(?:, final)? · (\d+:\d+) PM PST.*?"
                       r"Headline: (?:all )?(\d+) (?:of 51|chapters have passed)")
            for n, hour, count in re.findall(pattern, text(i)):
                hhmm = datetime.strptime(hour + " PM", "%I:%M %p").strftime("%H:%M")
                snapshots.append((n, str(i), hhmm, count))
        require(snapshots == [(r["check"], r["transcript_page"], r["time_pst"],
                               r["chapters_passed"]) for r in reports], "Monitor heading mismatch")
    finally:
        document.close()
    print("Source headings, page numbers and labels agree.")


def render(decisions, reports, counts):
    filters = "".join(
        f'<label><input type="checkbox" checked name="{status}"> {status.title()} ({total})</label>'
        for status, total in counts.items())
    rows = "".join(
        '<tr class="{verdict}"><td>{decision}</td><td>{target}</td><td>{verdict}</td>'
        '<td>{scope}</td><td>{transcript_page}</td></tr>\n'.format(
            **{key: escape(value) for key, value in r.items()}) for r in decisions)
    bars = "".join(
        '<li><b>{chapters_passed}</b><span style="height:{height}px"></span>'
        '<time>{time_pst}</time></li>\n'.format(height=int(r["chapters_passed"]) * 3, **r)
        for r in reports)
    template = (HERE / "dashboard.template").read_text(encoding="utf-8")
    return template.replace("@filters@", filters).replace("@rows@", rows).replace("@bars@", bars)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transcript", type=Path, help="Optional private source PDF")
    parser.add_argument("--render", action="store_true", help="Regenerate offline HTML")
    args = parser.parse_args()
    decisions, reports, people = map(read, ("referee", "monitor", "assignments"))
    counts = Counter(r["verdict"] for r in decisions)
    require(counts == {"PASSED": 15, "GAP": 6, "FAIL": 8}, "Verdict totals changed")
    require([r["decision"] for r in decisions] == [f"{i:02d}" for i in range(1, 30)],
            "Decision order or coverage changed")
    require([(r["group"], int(r["subagent"])) for r in people] ==
            [(g, i) for g, last in (("A", 13), ("B", 6)) for i in range(1, last + 1)],
            "Assignment labels changed")
    require(len(reports) == 11, "Incomplete monitor series")
    start = datetime(2026, 12, 26, 16, 55)
    for i, r in enumerate(reports):
        require(int(r["check"]) == i + 1 and r["time_pst"] ==
                (start + timedelta(minutes=30 * i)).strftime("%H:%M"), "Monitor labels changed")
    values = [int(r["chapters_passed"]) for r in reports]
    require(values[0] == 20 and values[-1] == 51 and values == sorted(values),
            "Monitor coverage changed")
    compare_public_records(decisions, reports)
    if args.transcript:
        compare_source(args.transcript, decisions, reports, people)
    dashboard = HERE / "dashboard.html"
    html = render(decisions, reports, counts)
    if args.render:
        dashboard.write_text(html, encoding="utf-8")
    require(dashboard.read_text(encoding="utf-8") == html, "Refresh with --render")
    print(f"{len(decisions)} decisions {dict(counts)}, {len(people)} numbered assignments")
    print(f"{len(reports)} reports, {values[0]} to {values[-1]} chapters recorded as passed")


if __name__ == "__main__":
    main()
