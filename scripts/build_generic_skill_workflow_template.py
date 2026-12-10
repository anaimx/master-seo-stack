"""Build and verify the skill-agnostic master Excel workflow template.

Creates deliverables/skill-workflows/generic-template/Skill development workflow template.xlsx
from deliverables/skill-workflows/generic-template/spec.json using the repository's navy/teal
SLA-style formatting without editing any shared scripts or existing workbooks.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata
import zipfile

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

from build_content_brief_workbook import INK, NAVY, PALE, ROOT, TEAL, line_count

TEMPLATE_DIR = ROOT / "deliverables/skill-workflows/generic-template"
DEFAULT_SPEC = TEMPLATE_DIR / "spec.json"
DEFAULT_OUTPUT = TEMPLATE_DIR / "Skill development workflow template.xlsx"
DEFAULT_PREVIEW = TEMPLATE_DIR / "preview"
EXISTING_WORKBOOKS_DIR = ROOT / "deliverables/skill-workflows/workbooks"
SOFFICE = Path("C:/Program Files/LibreOffice/program/soffice.exe")

EXPECTED_SHEETS = [
    "Overview",
    "Development workflow",
    "Skill requirements",
    "Deliverables and acceptance",
    "Sources and attribution",
]
EXPECTED_STATUS_OPTIONS = [
    "Not started",
    "In progress",
    "Under review",
    "Accepted",
    "Blocked",
]
REQUIRED_OVERVIEW_PROMPTS = [
    "[Skill name]",
    "[Intended users]",
    "[Problem to solve]",
    "[Scope]",
    "[Owner]",
]

# Domain-neutrality, anti-fabrication, and plain-English checks.
BANNED_SUBSTRINGS = [
    "seo",
    "serp",
    "backlink",
    "keyword",
    "search console",
    "gsc",
    "ga4",
    "cat food",
    "content-brief",
    "content brief",
    "nuttall",
    "agrici",
    "ahrefs",
    "semrush",
    "ai overview",
    "guaranteed ranking",
    "six offline",
    "seven response",
    "8 of 8",
    "33 of 33",
    "scenarios passed",
    "all tests passed",
    "private r&d",
    "source-edges",
    "candidate-bytes",
    "\u2014",
    "\u2013",
    "--",
    "\u201c",
    "\u201d",
    "\u2018",
    "\u2019",
    "delve",
    "tapestry",
    "pivotal",
    "crucial",
    "showcase",
    "underscore",
    "testament",
    "vibrant",
    "seamless",
    "holistic",
    "leverage",
]


def snapshot_existing_workbooks() -> dict[str, str]:
    workbooks = sorted(EXISTING_WORKBOOKS_DIR.glob("*.xlsx"))
    return {
        wb_path.relative_to(ROOT).as_posix(): hashlib.sha256(wb_path.read_bytes()).hexdigest()
        for wb_path in workbooks
    }


def add_template_sheet(
    wb: Workbook,
    index: int,
    sheet_spec: dict,
    status_options: list[str],
) -> None:
    name = sheet_spec["name"]
    title = sheet_spec["title"]
    note = sheet_spec["note"]
    headers = sheet_spec["headers"]
    rows = sheet_spec["rows"]
    widths = sheet_spec["widths"]
    status_col = sheet_spec.get("status_column")

    ws = wb.create_sheet(name)
    last_col = get_column_letter(len(headers))
    total_width = sum(widths)

    # Title banner (row 1) and reading note (row 2).
    for row_idx, text in [(1, title), (2, note)]:
        ws.merge_cells(start_row=row_idx, start_column=1, end_row=row_idx, end_column=len(headers))
        cell = ws.cell(row_idx, 1, text)
        cell.font = Font(
            name="Calibri",
            size=19 if row_idx == 1 else 11,
            bold=(row_idx == 1),
            color="FFFFFF" if row_idx == 1 else INK,
        )
        cell.fill = PatternFill("solid", fgColor=NAVY if row_idx == 1 else PALE)
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)

    ws.row_dimensions[1].height = 40
    note_lines = line_count(note, max(60.0, total_width * 0.85), wrap=True)
    ws.row_dimensions[2].height = max(38, note_lines * 17 + 12)
    ws.row_dimensions[3].height = 8

    # Table header row (row 4).
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(4, col_idx, header)
        cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=TEAL)
        is_centered = col_idx == 1 or col_idx == status_col
        cell.alignment = Alignment(
            horizontal="center" if is_centered else "left",
            vertical="center",
            wrap_text=True,
            indent=0 if is_centered else 1,
        )
    ws.row_dimensions[4].height = 32

    # Data rows (row 5 onward). Blank cells stay strictly None.
    cell_border = Border(
        bottom=Side(style="hair", color="D5DFE5"),
        right=Side(style="hair", color="E1E8ED"),
    )
    for row_idx, values in enumerate(rows, 5):
        max_lines = 1
        for col_idx, value in enumerate(values, 1):
            clean_value = None if (value is None or value == "") else value
            cell = ws.cell(row_idx, col_idx, clean_value)
            is_url = isinstance(clean_value, str) and clean_value.startswith("https://")
            is_centered = col_idx == 1 or col_idx == status_col
            cell.font = Font(
                name="Calibri",
                size=11,
                color="0563C1" if is_url else INK,
                underline="single" if is_url else None,
            )
            cell.alignment = Alignment(
                horizontal="center" if is_centered else "left",
                vertical="top",
                wrap_text=not is_url,
                indent=0 if is_centered else 1,
            )
            cell.border = cell_border
            if is_url:
                cell.hyperlink = clean_value
                cell.alignment = Alignment(vertical="top", wrap_text=False, shrink_to_fit=True, indent=1)
            if clean_value is not None:
                effective_width = max(8.0, widths[col_idx - 1] - (0 if is_centered else 3))
                max_lines = max(
                    max_lines,
                    line_count(str(clean_value), effective_width, wrap=not is_url),
                )
        ws.row_dimensions[row_idx].height = max(34, max_lines * 14 + 11)

    # Native Excel table (owns its own autofilter; never add sheet-level auto_filter).
    table = Table(displayName=f"SkillTemplateTable{index}", ref=f"A4:{last_col}{ws.max_row}")
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(table)

    # Status dropdown data validation where configured.
    if status_col is not None:
        col_letter = get_column_letter(status_col)
        formula = '"' + ",".join(status_options) + '"'
        dv = DataValidation(type="list", formula1=formula, allow_blank=True)
        dv.promptTitle = "Status"
        dv.prompt = "Choose a workflow status from the list."
        dv.errorTitle = "Invalid status"
        dv.error = "Select one of: " + ", ".join(status_options) + "."
        ws.add_data_validation(dv)
        dv.add(f"{col_letter}5:{col_letter}{ws.max_row}")

    # Column widths, freeze panes, view and printable layout.
    for col_idx, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    ws.freeze_panes = "C5" if len(headers) > 5 else "B5"
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 85
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.page_margins.left = ws.page_margins.right = 0.25
    ws.page_margins.top = ws.page_margins.bottom = 0.4
    ws.print_title_rows = "1:4"
    ws.print_options.horizontalCentered = True
    ws.print_area = f"A1:{last_col}{ws.max_row}"
    ws.oddFooter.center.text = f"{name} | Page &P of &N"
    ws.oddFooter.right.text = "Skill development template"
    ws.sheet_properties.outlinePr.summaryRight = False


def build_workbook(spec: dict, output_path: Path) -> None:
    wb = Workbook()
    wb.remove(wb.active)

    meta = spec["metadata"]
    wb.properties.creator = meta["creator"]
    wb.properties.title = meta["title"]
    wb.properties.subject = meta["subject"]
    wb.properties.description = meta["description"]
    wb.properties.language = meta["language"]
    wb.properties.keywords = meta["keywords"]

    status_options = spec["status_vocabulary"]
    for index, sheet_spec in enumerate(spec["sheets"], 1):
        add_template_sheet(wb, index, sheet_spec, status_options)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    wb.close()


def validate_template(output_path: Path, spec: dict) -> dict:
    # 1. Zip and raw XML integrity checks.
    inline_empty_hits = 0
    sheet_autofilter_hits = 0
    with zipfile.ZipFile(output_path) as archive:
        assert archive.testzip() is None, "Corrupt zip entry detected"
        for member in archive.namelist():
            if member.startswith("xl/worksheets/sheet") and member.endswith(".xml"):
                xml = archive.read(member).decode("utf-8")
                inline_empty_hits += xml.count('t="inlineStr"></c>')
                sheet_autofilter_hits += xml.count("<autoFilter")
    assert inline_empty_hits == 0, f"Found {inline_empty_hits} empty inlineStr cells"
    assert sheet_autofilter_hits == 0, f"Found {sheet_autofilter_hits} duplicate sheet-level autoFilter tags"

    # 2. Reload workbook and verify metadata, sheets, exact cells, None blanks, tables, dropdowns, prose.
    wb = load_workbook(output_path)
    assert wb.sheetnames == EXPECTED_SHEETS, f"Unexpected sheets: {wb.sheetnames}"
    assert spec["status_vocabulary"] == EXPECTED_STATUS_OPTIONS

    meta = spec["metadata"]
    assert wb.properties.creator == meta["creator"]
    assert wb.properties.title == meta["title"]
    assert wb.properties.subject == meta["subject"]
    assert wb.properties.description == meta["description"]
    assert wb.properties.language == meta["language"]
    assert wb.properties.keywords == meta["keywords"]

    expected_formula = '"' + ",".join(EXPECTED_STATUS_OPTIONS) + '"'
    table_ranges: dict[str, str] = {}
    dropdowns: dict[str, dict] = {}
    blank_cell_counts: dict[str, int] = {}
    nonblank_cell_counts: dict[str, int] = {}
    status_values_found: set[str] = set()
    all_text_chunks: list[str] = []

    for ws, sheet_spec in zip(wb.worksheets, spec["sheets"]):
        headers = sheet_spec["headers"]
        rows = sheet_spec["rows"]
        status_col = sheet_spec.get("status_column")
        expected_last_col = get_column_letter(len(headers))
        expected_table_ref = f"A4:{expected_last_col}{len(rows) + 4}"

        assert ws.title == sheet_spec["name"]
        assert ws.cell(1, 1).value == sheet_spec["title"]
        assert ws.cell(2, 1).value == sheet_spec["note"]
        assert list(next(ws.iter_rows(min_row=4, max_row=4, values_only=True))) == headers
        assert ws.max_row == len(rows) + 4 and ws.max_column == len(headers)

        # Verify exact saved cells including strict None comparison.
        saved_rows = list(ws.iter_rows(min_row=5, max_row=ws.max_row, values_only=True))
        expected_rows = [
            tuple(None if (v is None or v == "") else v for v in row)
            for row in rows
        ]
        assert saved_rows == expected_rows, f"Row mismatch on {ws.title}"
        assert [row[0] for row in saved_rows] == list(range(1, len(rows) + 1))

        # Verify table count and exact ref.
        assert len(ws.tables) == 1, f"Expected 1 table on {ws.title}"
        table = next(iter(ws.tables.values()))
        assert table.ref == expected_table_ref, f"Table ref mismatch on {ws.title}: {table.ref}"
        table_ranges[ws.title] = table.ref

        # Verify freeze panes and print setup.
        assert ws.freeze_panes == ("C5" if len(headers) > 5 else "B5")
        assert ws.print_title_rows == "$1:$4"
        assert ws.page_setup.orientation == "landscape"

        # Verify dropdown validations.
        dvs = list(ws.data_validations.dataValidation)
        if status_col is not None:
            assert len(dvs) == 1, f"Expected 1 status dropdown on {ws.title}"
            dv = dvs[0]
            col_letter = get_column_letter(status_col)
            expected_sqref = f"{col_letter}5:{col_letter}{ws.max_row}"
            assert dv.type == "list"
            assert dv.formula1 == expected_formula, f"Unexpected formula1 on {ws.title}: {dv.formula1}"
            assert str(dv.sqref) == expected_sqref, f"Unexpected sqref on {ws.title}: {dv.sqref}"
            dropdowns[ws.title] = {"range": str(dv.sqref), "options": EXPECTED_STATUS_OPTIONS}
            for r in range(5, ws.max_row + 1):
                val = ws.cell(r, status_col).value
                status_values_found.add(val)
                assert val == "Not started", f"Expected initial status 'Not started' at {ws.title}!{col_letter}{r}, got {val!r}"
        else:
            assert len(dvs) == 0, f"Unexpected data validation on {ws.title}"

        # Per-cell checks: no formulas, errors, comments, empty strings, banned terms, or non-Latin text.
        blanks = 0
        nonblanks = 0
        for row_cells in ws.iter_rows():
            for cell in row_cells:
                assert cell.comment is None, f"Unexpected comment at {ws.title}!{cell.coordinate}"
                assert cell.data_type not in {"f", "e"}, f"Unexpected formula/error at {ws.title}!{cell.coordinate}"
                assert cell.value != "", f"Empty string stored at {ws.title}!{cell.coordinate}"
                if cell.row >= 5:
                    if cell.value is None:
                        blanks += 1
                    else:
                        nonblanks += 1
                        assert cell.alignment.wrap_text or cell.hyperlink or isinstance(cell.value, int)
                if isinstance(cell.value, str):
                    lowered = cell.value.lower()
                    for term in BANNED_SUBSTRINGS:
                        assert term not in lowered, f"Banned term {term!r} at {ws.title}!{cell.coordinate}"
                    assert not re.search(
                        r"[\u0400-\u052f\u0600-\u06ff\u3040-\u30ff\u3400-\u9fff]",
                        cell.value,
                    ), f"Non-Latin text at {ws.title}!{cell.coordinate}"
                    all_text_chunks.append(cell.value)

        blank_cell_counts[ws.title] = blanks
        nonblank_cell_counts[ws.title] = nonblanks
        assert max(ws.row_dimensions[r].height or 0 for r in range(5, ws.max_row + 1)) < 409

    # Verify required neutral editable prompts exist on Overview.
    overview_text = "\n".join(
        str(v)
        for row in wb["Overview"].iter_rows(min_row=5, values_only=True)
        for v in row
        if v is not None
    )
    for prompt in REQUIRED_OVERVIEW_PROMPTS:
        assert prompt in overview_text, f"Missing required overview prompt: {prompt}"

    # Verify Sources and attribution URL cells are strictly blank (None).
    sources_ws = wb["Sources and attribution"]
    for r in range(5, sources_ws.max_row + 1):
        assert sources_ws.cell(r, 4).value is None, f"Expected blank URL at Sources and attribution!D{r}"
        assert sources_ws.cell(r, 4).hyperlink is None

    # Verify Subject-matter specialist is present and SEO specialist is absent.
    full_prose = "\n".join(all_text_chunks)
    assert "Subject-matter specialist" in full_prose
    assert "SEO specialist" not in full_prose

    # Verify read_only and data_only reload roundtrip preserves blanks and sheet names.
    for read_only in (True, False):
        check_wb = load_workbook(output_path, read_only=read_only, data_only=True)
        assert check_wb.sheetnames == EXPECTED_SHEETS
        for ws, sheet_spec in zip(check_wb.worksheets, spec["sheets"]):
            reloaded = list(ws.iter_rows(min_row=5, max_row=len(sheet_spec["rows"]) + 4, values_only=True))
            expected_rows = [
                tuple(None if (v is None or v == "") else v for v in row)
                for row in sheet_spec["rows"]
            ]
            assert reloaded == expected_rows, f"Reload mismatch (read_only={read_only}) on {ws.title}"
        check_wb.close()

    wb.close()

    return {
        "workbook": output_path.relative_to(ROOT).as_posix(),
        "sha256": hashlib.sha256(output_path.read_bytes()).hexdigest(),
        "sheets": EXPECTED_SHEETS,
        "table_ranges": table_ranges,
        "dropdowns": dropdowns,
        "initial_statuses_observed": sorted(status_values_found),
        "blank_data_cells": blank_cell_counts,
        "nonblank_data_cells": nonblank_cell_counts,
        "formulas": 0,
        "errors": 0,
        "comments": 0,
        "empty_inline_str_xml": inline_empty_hits,
        "duplicate_sheet_autofilter_xml": sheet_autofilter_hits,
        "roundtrip_read_only_and_data_only": "PASS",
        "domain_neutral_english_check": "PASS",
        "metadata_integrity": meta,
    }


def normalized(value: object) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(value)))


def render_and_check(output_path: Path, spec: dict, preview_dir: Path, profile_dir: Path) -> dict:
    import pymupdf

    preview_dir.mkdir(parents=True, exist_ok=True)
    profile_dir.mkdir(parents=True, exist_ok=True)

    before_hash = hashlib.sha256(output_path.read_bytes()).hexdigest()
    command = [
        str(SOFFICE),
        f"-env:UserInstallation={profile_dir.resolve().as_uri()}",
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        str(preview_dir),
        str(output_path),
    ]
    subprocess.run(command, check=True, capture_output=True, timeout=60)
    assert hashlib.sha256(output_path.read_bytes()).hexdigest() == before_hash

    pdf_path = preview_dir / f"{output_path.stem}.pdf"
    assert pdf_path.is_file(), f"Missing rendered PDF: {pdf_path}"

    pdf = pymupdf.open(pdf_path)
    full_pdf_text = normalized("".join(page.get_text() for page in pdf))

    # Check every non-blank cell across titles, notes, headers and data rows appears in rendered PDF text.
    missing_cells = []
    checked_nonblank = 0
    for sheet_spec in spec["sheets"]:
        sheet_name = sheet_spec["name"]
        for label, value in [("title", sheet_spec["title"]), ("note", sheet_spec["note"])]:
            checked_nonblank += 1
            if normalized(value) not in full_pdf_text:
                missing_cells.append({"sheet": sheet_name, "cell": label, "text": str(value)})
        for col_idx, header in enumerate(sheet_spec["headers"], 1):
            checked_nonblank += 1
            if normalized(header) not in full_pdf_text:
                missing_cells.append({"sheet": sheet_name, "cell": f"header:{col_idx}", "text": str(header)})
        for row_idx, row in enumerate(sheet_spec["rows"], 5):
            for col_idx, value in enumerate(row, 1):
                if value is None:
                    continue
                checked_nonblank += 1
                if normalized(value) not in full_pdf_text:
                    missing_cells.append({
                        "sheet": sheet_name,
                        "cell": f"{get_column_letter(col_idx)}{row_idx}",
                        "text": str(value),
                    })

    assert not missing_cells, f"Missing rendered cell text: {missing_cells[:5]}"

    # Clean any stale page PNGs from earlier renders before exporting fresh previews.
    for old_png in preview_dir.glob("page-*.png"):
        old_png.unlink()

    # Export per-page high-resolution PNG previews for visual inspection.
    rendered_pngs = []
    for page_idx, page in enumerate(pdf, 1):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0))
        png_path = preview_dir / f"page-{page_idx:02d}.png"
        pix.save(str(png_path))
        rendered_pngs.append(
            {
                "page": page_idx,
                "file": png_path.relative_to(ROOT).as_posix(),
                "width_px": pix.width,
                "height_px": pix.height,
                "first_line": (page.get_text().strip().splitlines() or [""])[0],
            }
        )
    page_count = len(pdf)
    pdf.close()

    return {
        "pdf": pdf_path.relative_to(ROOT).as_posix(),
        "pdf_sha256": hashlib.sha256(pdf_path.read_bytes()).hexdigest(),
        "rendered_pages": page_count,
        "checked_nonblank_cells": checked_nonblank,
        "missing_nonblank_cells": len(missing_cells),
        "pages": rendered_pngs,
        "render_text_check": "PASS",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, default=DEFAULT_SPEC)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--preview-dir", type=Path, default=DEFAULT_PREVIEW)
    parser.add_argument(
        "--lo-profile",
        type=Path,
        default=Path(tempfile.gettempdir()) / "lo-generic-skill-template-profile",
    )
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()

    before_existing = snapshot_existing_workbooks()
    assert len(before_existing) == 47, f"Expected 47 existing workbooks, found {len(before_existing)}"

    spec = json.loads(args.spec.read_text(encoding="utf-8-sig"))
    build_workbook(spec, args.output)
    validation = validate_template(args.output, spec)

    render_result = None
    if args.render:
        render_result = render_and_check(args.output, spec, args.preview_dir, args.lo_profile)

    after_existing = snapshot_existing_workbooks()
    assert after_existing == before_existing, "One or more existing collection workbooks changed!"

    report = {
        "spec": args.spec.relative_to(ROOT).as_posix(),
        "spec_sha256": hashlib.sha256(args.spec.read_bytes()).hexdigest(),
        "validation": validation,
        "render": render_result,
        "existing_47_workbooks_unchanged": True,
        "existing_47_count": len(after_existing),
        "existing_47_manifest_sha256": hashlib.sha256(
            json.dumps(after_existing, sort_keys=True).encode("utf-8")
        ).hexdigest(),
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
