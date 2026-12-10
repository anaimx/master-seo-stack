"""Build the English manager workbook with openpyxl; no network or spreadsheet app required.

Run from any directory. Optional --evidence JSON supplies reviewed manager-facing
pilot findings and sample excerpts. Absent evidence stays explicitly pending.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import textwrap
import zipfile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "deliverables/content-brief/content-brief-workflow-and-service-standard.xlsx"
DEFAULT_EVIDENCE = ROOT / "deliverables/content-brief/workbook-evidence.json"
DATE = "2026-12-10"
NAVY, TEAL, PALE, INK = "17324D", "11665E", "E9F3F0", "202D39"


def row(*values: str | int) -> list[str | int]:
    return list(values)


def content(evidence: dict) -> list[tuple]:
    status = evidence.get("pilot_status", "Pending independent review")
    result = evidence.get("pilot_result", "The current pilot has not been accepted. Do not treat historical tests as acceptance of the current instructions.")
    overview = [
        row(1, "Purpose", "Give managers a repeatable way to commission, review and approve content briefs before writing starts.", "Manager", "Use Delivery workflow for a request; use Service standard to agree the handoff."),
        row(2, "What the service delivers", "A page brief or lean outline with audience needs, supported facts, writing instructions and clear open questions.", "SEO lead", "A brief is not a finished article or a published page."),
        row(3, "Start without a questionnaire", "A topic alone starts a useful editorial brief. Reuse supplied context and state only assumptions that change the plan.", "SEO lead", "Ask guided questions only when requested. Missing product facts withhold claims, not the selection framework."),
        row(4, "Three brief modes", "New page; improve an existing page; outline only. Choose the smallest output that meets the request.", "SEO lead", "Improve mode preserves useful existing copy; outline only stops before full drafting."),
        row(5, "Batch planning", "Read shared business context once, group queries by reader task, check existing page ownership, then allocate pages.", "SEO lead", "Do not turn every keyword into a separate page."),
        row(6, "Current pilot", status, "Independent reviewer", result),
        row(7, "Historical evidence", "The acceptance report dated 2026-12-06 records 8 of 8 offline scenarios and 33 of 33 criteria passing for the earlier instructions.", "Independent reviewer", "That record applies to its reviewed revision. It is not a current pilot result or an SEO outcome."),
        row(8, "Commercial agreement", "Turnaround, revision allowance, approval owner and commercial terms are pending agreement.", "Manager and client", "Do not quote a delivery deadline or revision count until agreed."),
        row(9, "How to read status", "Completed means a recorded activity. Proposed means the intended process. Pending means the needed decision or check is still open.", "Manager", "Draftable describes a supported section, not publication approval."),
        row(10, "Sources", "Selected public references explain specific briefing methods and data handling. They are not a complete history of every influence.", "SEO lead", "Sources and attribution lists their exact use and rights notes; URLs are clickable."),
    ]
    development = [
        row(1, "Review the earlier briefing process", "SEO lead", "Earlier instructions and source review", "Earlier new-page, improvement and outline paths documented", "Completed historical work", "Source comparison and acceptance report dated 2026-12-06; applies only to the earlier revision."),
        row(2, "Check the earlier process with realistic cases", "Independent reviewer", "Eight offline cases and withheld review criteria", "Earlier report records 8 of 8 cases and 33 of 33 criteria passing", "Completed historical work", "Fictional inputs on one model; does not prove live delivery, search results or client outcomes."),
        row(3, "Set the company working requirements", "Manager", "Current request: immediate execution, guided option, batch planning and English handoff", "A practical workflow and proposed service standard", "Completed requirement capture", "The current request supplies these requirements; it does not set turnaround or revision limits."),
        row(4, "Write the company briefing instructions", "SEO lead", "Confirmed requirements and earlier briefing safeguards", "Instructions that start useful work without a long questionnaire", evidence.get("instruction_status", "Implemented; independent review pending"), evidence.get("instruction_result", "Current instructions cover immediate editorial briefs, guided choices, batch grouping and health-claim review; implementation is not acceptance.")),
        row(5, "Run and review the current pilot", "Independent reviewer", "Current instructions and representative requests", "Observed answers, criterion results and named limitations", status, result),
        row(6, "Review an English sample brief", "Manager and independent reviewer", "Observed English sample and supplied business context", "A checkable sample with assumptions and open facts identified", evidence.get("sample_status", "Pending observed sample"), evidence.get("sample_result", "The sample must come from the observed pilot; a translation must not be presented as the original response.")),
        row(7, "Agree the service standard", "Manager and client", "Delivery workflow, scope and sample", "Approved owners, turnaround and revision allowance", "Proposed; pending agreement", "Confirm who approves the brief and how scope changes are priced or scheduled."),
        row(8, "Keep the process current", "SEO lead", "Feedback, factual corrections and changing public guidance", "Updated instructions and a recorded review", "Proposed ongoing practice", "Repeat affected checks after material changes; preserve valid earlier work."),
    ]
    delivery = [
        row(1, "Choose the request path", "SEO lead", "Topic, URL, outline request or batch", "Selected mode and path: default, guided or batch", "Start with what is supplied", "Default: proceed without routine questions. Guided: use short conversational turns only if requested."),
        row(2, "Record known context", "SEO lead; owner confirms facts", "Known audience, market, language, real offers, exclusions and URLs", "Reusable context and a short assumptions list", "Topic-only input is enough for an editorial brief", "Follow an explicit output-language request, otherwise the conversation language. Do not invent a business, country or CTA."),
        row(3, "Plan page ownership", "SEO lead", "Reader tasks, every supplied keyword and any known page inventory", "Complete provisional grouping and existing or proposed owners", "Give merge/split reasons before allocating pages", "Without search or site evidence, overlap and site-wide ownership are not checked. For large batches, provide a map and pilot unless all briefs are requested now."),
        row(4, "Assess the available evidence", "SEO lead", "Page copy, dated facts, customer questions and any search exports", "Editorial, business-led or search-supported brief with clear coverage", "Label search coverage not checked when absent", "Missing search data must not prevent a useful full brief. Missing existing-page copy permits a review plan, not an invented page comparison."),
        row(5, "Check facts and reader questions", "SEO lead; subject reviewer", "Supplied sources and dates", "Supported claims, questions and exact missing facts", "Separate observed, derived and hypothetical questions", "Do not invent prices, keyword metrics, stock, warranties or product claims."),
        row(6, "Write the right output", "SEO lead", "Page plan and supported facts", "New-page section brief, Keep/Strengthen/Add/Retire map, or lean outline", "Match the requested mode", "Give each section a reader task, writing cue, proof needed and a check the writer can apply."),
        row(7, "Check specialist claims", "SEO lead; qualified subject reviewer", "Health, animal nutrition, automotive or high-stakes conversion topics", "Specific evidence and review needs within the brief", "Use relevant expert evidence for health advice", "Manufacturer labels support exact composition, not independent health superiority. Do not invent feeding prescriptions, test results or product winners."),
        row(8, "Prepare the handoff", "SEO lead", "Section plan, supplied destinations and approved proof", "Title, H1, description, section order, links, media notes and CTA where relevant", "Use only real supplied destinations and proof", "Outline-only work stops at headings, short notes and open facts; it does not need a full handoff table."),
        row(9, "Review readiness", "SEO lead; subject reviewer", "Draft brief and claim checks", "Draftable instructions and specific blocked claims", "Withhold only what depends on the missing evidence", "Keep a section useful when its ranking, price or proof is missing; block the whole section only if its central answer depends on that fact."),
        row(10, "Approve or request revisions", "Named approval owner", "Brief, open facts and agreed scope", "Recorded approval or one consolidated revision request", "Approval covers the brief only", "Writing, design, implementation, tracking and publication require their own decisions."),
        row(11, "Resume with new information", "SEO lead", "Corrected facts, matching exports or owner decisions", "Updated affected sections and remaining open items", "Check target, dates, scope and source before reuse", "Reject unrelated files; preserve valid work rather than restarting the entire brief."),
    ]
    standard = [
        row(1, "Minimum starting input", "Provide a topic or reader task. For improvement work, provide the existing URL and available page copy.", "Requester; SEO lead", "Useful editorial brief or requested lean outline", "Ready to start with a topic alone", "Without existing copy, label the baseline and Keep/Strengthen/Add/Retire review not checked; offer a review plan."),
        row(2, "Default path", "Begin immediately. Use reversible planning assumptions and leave unconfirmed business facts open.", "SEO lead", "Usable first output without a long intake form", "Required working approach", "Assumptions are planning choices, not invented facts or measured demand."),
        row(3, "Guided path", "Offer short conversational choices when the requester asks for guidance.", "SEO lead; requester", "A clarified decision followed by useful work", "Optional", "Do not replace a conversation with a long questionnaire."),
        row(4, "Batch path", "Reuse common context, map every keyword to a reader-task group and proposed owner, and explain merges or splits before briefing pages.", "SEO lead", "Complete provisional map and a pilot for a large batch", "All briefs proceed if explicitly requested now", "A pilot is not a mandatory approval pause. Without search evidence, do not claim measured overlap or confirmed page ownership."),
        row(5, "Optional inputs", "Use dated search results, Search Console exports, customer questions and competitor pages when supplied or separately authorized.", "Requester; SEO lead", "Stronger evidence and more precise gaps", "Optional; absent data is not checked", "Paid research and live collection need separate authorization; never request credentials in the brief."),
        row(6, "Mode acceptance", "New-page work defines sections; improvement work preserves and maps existing copy; outline-only work stops at headings and short notes.", "Reviewer", "An output that matches the request", "Required before acceptance", "Do not add full article prose to an outline-only request."),
        row(7, "Claim acceptance", "Check material claims against supplied sources, dates and qualifiers. Keep question origins clear.", "Subject reviewer; SEO lead", "Supported instructions with exact open facts", "Required before acceptance", "Do not fabricate numbers, sources, reviews, guarantees or unsupported business offers."),
        row(8, "Blocked facts", "Withhold the affected claim and name the missing fact or owner. Block a whole section only when its main answer depends on it.", "SEO lead; fact owner", "Usable supported instructions and a precise request to resume", "Required when a material fact is missing", "Missing product rankings or prices must not reduce a useful selection guide to an empty skeleton."),
        row(9, "Readiness and approval", "Record approval by the agreed owner after reviewing scope, claims, open facts and writer instructions.", "Approval owner: pending agreement", "Approved brief or clear revisions", "Approval process pending agreement", "Brief approval is not approval to publish or proof that a page or funnel works."),
        row(10, "Revisions", "Resolve factual corrections and agreed review comments; identify new topics or changed scope separately.", "Manager; requester; SEO lead", "Revised brief and a recorded scope decision", "Revision count and allowance pending agreement", "Do not promise unlimited revisions or invent a fixed allowance."),
        row(11, "Turnaround", "Agree the due date after confirming scope, inputs, review availability and any blocked sections.", "Manager and requester", "An agreed delivery date and response expectations", "Pending agreement", "No hourly or day-based SLA has been committed."),
        row(12, "Service boundary", "Deliver briefing guidance. Writing, build work, publication, paid research and live outcome measurement are separate scopes.", "Manager", "A clear handoff without implied execution", "Required scope boundary", "The service promises a defined workflow output, not rankings, traffic, leads or AI citations."),
        row(13, "Evidence proportion", "Use the sources needed for the decision and state important limits in plain English.", "SEO lead", "Traceable facts without unnecessary reporting overhead", "Required working approach", "Do not make elaborate evidence tables mandatory for a simple business-led outline."),
        row(14, "Language and market", "Follow an explicit language request, otherwise the conversation language. Use the stated market or a geographic cue in the topic.", "SEO lead", "Brief in the requested language with honest market assumptions", "Required working approach", "If no market is supported, leave it broad or unspecified instead of inventing a country or currency."),
        row(15, "Health and product claims", "Specify qualified clinical or veterinary review and appropriate expert evidence for health, nutrition, safety or treatment advice.", "Subject reviewer; SEO lead", "Useful selection guidance with unsupported recommendations withheld", "Required when the topic affects health", "Product labels alone do not prove independent health superiority. Do not invent product winners, feeding prescriptions or firsthand tests."),
    ]
    sources = [
        row(1, "Google Search Console: Performance report", "https://support.google.com/webmasters/answer/7576553", "Interpret optional query/page data with its date, country and device context; do not treat an omitted query as no demand.", "Official help; read on 2026-12-10", "Google documentation linked as an external reference; no report data or document text redistributed."),
        row(2, "Google Search Console: direct report export", "https://support.google.com/webmasters/answer/12919797", "Use CSV or Excel as a simple input route. Check report filters and the export's representative-row limit; exported unavailable values can become zero.", "Official help; read on 2026-12-10", "Google documentation linked as an external reference; an export is not a complete census of every query."),
        row(3, "Google Chrome: read pages offline", "https://support.google.com/chrome/answer/7343019?hl=en&co=GENIE.Platform%3DDesktop", "Save the current page as input to an improvement brief when a connector is unavailable. A saved page does not prove a rendered layout check.", "Official help; read on 2026-12-10", "Google documentation linked as an external reference; page content retains its own rights."),
        row(4, "SEO Skill by Ian Nuttall: next-page planning", "https://seoskill.dev/docs/next", "Support business context, existing page ownership and a real reason to publish each page. The company workflow does not adopt its hosted service.", "Public guide; read on 2026-12-10", "SEO Skill / Ian Nuttall. Historical repository source review records Apache-2.0 at revision 534d90eb9f90fa954153c1c0031bb30293aff04f; current web documentation is an external reference."),
        row(5, "SEO Skill by Ian Nuttall: research", "https://seoskill.dev/docs/research", "Support reading page types and competitor outlines, and checking query overlap before deciding between one page and several. Word counts are not mandatory targets.", "Public guide; read on 2026-12-10", "SEO Skill / Ian Nuttall. Original company instructions summarize the method; no hosted features, service access or source implementation are included."),
        row(6, "Claude SEO: content brief", "https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-content-brief/SKILL.md", "Compare new, improvement and outline modes, business relevance and hub coverage. The company workflow is an original synthesis; it rejects rigid word-count and keyword-density quotas.", "Pinned file read on 2026-12-10", "Claude SEO by Daniel Agrici; this content-brief file credits puneetindersingh as author and original author and declares MIT. No upstream prompt or code is redistributed."),
        row(7, "FLOW attribution", "https://github.com/AgriciDaniel/flow", "Preserve the attribution attached to the earlier source review. FLOW is not a required operating framework for this briefing service, and no FLOW prompt text is included.", "Attribution record; link read on 2026-12-10", "Framework and prompts © Daniel Agrici, CC BY 4.0. Separate from the Claude SEO wrapper license."),
        row(8, "Creative Commons Attribution 4.0", "https://creativecommons.org/licenses/by/4.0/", "Identify the license named in the FLOW attribution above.", "License deed read on 2026-12-10", "Attribution does not imply endorsement or permission to relicense separately licensed material."),
    ]
    sample = evidence.get("sample_rows", [
        row(1, "Sample status", "Pending observed English sample", "Independent reviewer", "No sample acceptance claim is made in this initial workbook."),
        row(2, "Expected subject", "Best cat food in Malaysia", "Current pilot request", "Use the actual supplied context and observed response; do not invent brand rankings, prices or nutrition claims."),
        row(3, "Review boundary", "A sample can show how the workflow behaves on the supplied request.", "Manager", "It cannot prove live search demand, rankings, commercial results or publication readiness."),
    ])
    return [
        ("Overview", "Content brief workflow and service standard", "Manager reading guide | Prepared 2026-12-10 | " + status, ["ID", "Area", "What to know", "Owner", "Manager checkpoint"], overview, [7, 25, 68, 24, 66]),
        ("Development workflow", "How the briefing process is developed", "Completed historical work is separate from the current pilot and proposed operating practice.", ["ID", "Action", "Owner", "Input", "Output", "Status", "Checkpoint / evidence"], development, [7, 31, 24, 39, 43, 26, 56]),
        ("Delivery workflow", "How to deliver a content brief", "Operational sequence | Use the smallest output that answers the request.", ["ID", "Action", "Owner", "Input", "Output", "Checkpoint", "Branch / exception"], delivery, [7, 30, 25, 42, 44, 38, 53]),
        ("Service standard", "What the briefing service includes", "Proposed operating standard | Turnaround, revision allowance and approval ownership remain pending agreement.", ["ID", "Area", "Working standard", "Owner", "Output", "Agreement / acceptance", "Limit / exception"], standard, [7, 25, 62, 29, 42, 40, 55]),
        ("Sources and attribution", "Selected public sources and attribution", "Selected references for content briefing only; not a complete provenance inventory. Each URL opens the same address shown in its cell.", ["ID", "Source", "URL", "How this reference is used", "Review status", "Attribution / rights note"], sources, [7, 37, 64, 68, 30, 72]),
        ("Sample brief", "Observed sample and review notes", "English sample excerpts or acceptance summary | " + evidence.get("sample_status", "Pending observed sample"), ["ID", "Brief element", "Observed content / finding", "Basis", "Acceptance note / limit"], sample, [7, 29, 76, 35, 70]),
    ]


def line_count(text: str, width: float, wrap: bool = True) -> int:
    if not wrap:
        return 1
    return sum(max(1, len(textwrap.wrap(part, width=max(4, int(width - 3)), break_long_words=True))) for part in text.split("\n"))


def add_sheet(wb: Workbook, index: int, spec: tuple) -> None:
    name, title, note, headers, rows, widths = spec
    ws = wb.create_sheet(name)
    last = get_column_letter(len(headers))
    for r, text in [(1, title), (2, note)]:
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(headers))
        c = ws.cell(r, 1, text)
        c.font = Font(name="Calibri", size=19 if r == 1 else 11, bold=r == 1, color="FFFFFF" if r == 1 else INK)
        c.fill = PatternFill("solid", fgColor=NAVY if r == 1 else PALE)
        c.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 40
    ws.row_dimensions[2].height = 42
    ws.row_dimensions[3].height = 8
    for col, header in enumerate(headers, 1):
        c = ws.cell(4, col, header)
        c.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=TEAL)
        c.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[4].height = 30
    for r, values in enumerate(rows, 5):
        max_lines = 1
        for col, value in enumerate(values, 1):
            c = ws.cell(r, col, value if value != "" else None)
            is_url = isinstance(value, str) and value.startswith("https://")
            c.font = Font(name="Calibri", size=11, color="0563C1" if is_url else INK, underline="single" if is_url else None)
            c.alignment = Alignment(vertical="top", wrap_text=not is_url)
            c.border = Border(bottom=Side(style="hair", color="D5DFE5"))
            if is_url:
                c.hyperlink = value
                c.alignment = Alignment(vertical="top", wrap_text=False, shrink_to_fit=True)
            max_lines = max(max_lines, line_count(str(value), widths[col - 1], not is_url))
        ws.row_dimensions[r].height = max(48, max_lines * 16 + 18)
    table = Table(displayName=f"BriefTable{index}", ref=f"A4:{last}{ws.max_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False)
    ws.add_table(table)
    for col, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "C5" if len(headers) > 5 else "B5"
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 85
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1 if name == "Sample brief" else 0
    ws.page_margins.left = ws.page_margins.right = 0.25
    ws.page_margins.top = ws.page_margins.bottom = 0.4
    ws.print_title_rows = "1:4"
    ws.print_options.horizontalCentered = True
    ws.print_area = f"A1:{last}{ws.max_row}"
    ws.oddFooter.center.text = f"{name} | Page &P of &N"
    ws.oddFooter.right.text = DATE
    ws.sheet_properties.outlinePr.summaryRight = False


def validate(path: Path, specs: list[tuple]) -> dict:
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        for name in archive.namelist():
            if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
                xml = archive.read(name).decode("utf-8")
                assert 't="inlineStr"></c>' not in xml
                assert "<autoFilter" not in xml, "A table already owns its filter"
    wb = load_workbook(path)
    assert wb.sheetnames == [spec[0] for spec in specs]
    banned = ["source-edges", "runtime", "candidate-bytes", "semantic", "private r&d", "company conflict", "ai detector", "ai-detector", "\u2014", "\u2013"]
    links = 0
    for ws, spec in zip(wb, specs):
        _, title, note, headers, rows, widths = spec
        assert all(len(values) == len(headers) for values in rows)
        assert [values[0] for values in rows] == list(range(1, len(rows) + 1))
        assert ws.cell(1, 1).value == title and ws.cell(2, 1).value == note
        assert list(next(ws.iter_rows(min_row=4, max_row=4, values_only=True))) == headers
        assert list(ws.iter_rows(min_row=5, values_only=True)) == [tuple(values) for values in rows]
        assert ws.max_row == len(rows) + 4 and ws.max_column == len(headers)
        assert len(ws.tables) == 1
        assert next(iter(ws.tables.values())).ref == f"A4:{get_column_letter(ws.max_column)}{ws.max_row}"
        assert ws.freeze_panes and ws.print_title_rows == "$1:$4"
        for cells in ws:
            for cell in cells:
                assert cell.comment is None
                assert cell.data_type not in {"f", "e"}
                if isinstance(cell.value, str):
                    assert not any(term in cell.value.lower() for term in banned), (ws.title, cell.coordinate)
                    # Authored workbook prose is English; symbols and public URL escapes are allowed.
                    assert not re.search(r"[\u0400-\u052f\u0600-\u06ff\u3040-\u30ff\u3400-\u9fff]", cell.value)
                    if cell.value.startswith("https://"):
                        assert cell.hyperlink and cell.hyperlink.target == cell.value
                        links += 1
                if cell.row >= 5 and cell.value is not None:
                    assert cell.alignment.wrap_text or cell.hyperlink or isinstance(cell.value, int)
        assert max(ws.row_dimensions[r].height or 0 for r in range(5, ws.max_row + 1)) < 409
    for read_only in (True, False):
        second = load_workbook(path, read_only=read_only, data_only=True)
        assert second.sheetnames == wb.sheetnames
        second.close()
    summary = {"workbook": str(path), "sheets": len(wb.worksheets), "data_rows": {ws.title: ws.max_row - 4 for ws in wb}, "public_hyperlinks": links, "formulas": 0, "comments": 0, "roundtrip": "PASS", "language": "English authored prose; literal forbidden-term and script checks passed"}
    wb.close()
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--evidence", type=Path, default=DEFAULT_EVIDENCE)
    args = parser.parse_args()
    evidence = json.loads(args.evidence.read_text(encoding="utf-8")) if args.evidence.exists() else {}
    specs = content(evidence)
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = "ANA Studio"
    wb.properties.title = "Content brief workflow and service standard"
    wb.properties.subject = "Manager workflow, service agreement and selected public references"
    wb.properties.description = "English manager workbook. Current pilot results are reported separately from historical evidence."
    wb.properties.language = "en-GB"
    for index, spec in enumerate(specs, 1):
        add_sheet(wb, index, spec)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.output)
    wb.close()
    print(json.dumps(validate(args.output, specs), indent=2))


if __name__ == "__main__":
    main()
