"""Build English skill-development workbooks from reviewed per-skill specifications."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from openpyxl import Workbook
from build_content_brief_workbook import ROOT, add_sheet, validate

SPEC_DIR = ROOT / 'deliverables/skill-workflows/specs'
OUTPUT_DIR = ROOT / 'deliverables/skill-workflows/workbooks'


def build_one(path: Path) -> dict:
    document = json.loads(path.read_text(encoding='utf-8-sig'))
    name = document['skill']
    assert path.stem == name and (ROOT / 'skills' / name / 'SKILL.md').is_file()
    specs = []
    for sheet in document['sheets']:
        specs.append((sheet['name'], sheet['title'], sheet['note'], sheet['headers'], sheet['rows'], sheet['widths']))
    assert [s[0] for s in specs] == ['Overview', 'Development workflow', 'Skill requirements', 'Deliverables and acceptance', 'Sources and attribution']
    assert len(specs[1][4]) >= 8 and len(specs[2][4]) >= 5 and len(specs[3][4]) >= 6
    prose = '\n'.join(str(v) for spec in specs for values in spec[4] for v in values)
    assert 'SEO lead' not in prose
    assert 'SEO specialist' in prose
    assert 'skill' in specs[0][1].lower()
    assert document.get('source_files_read') and document.get('evidence_basis')
    assert all(len(s[3]) == len(s[5]) for s in specs)
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = 'ANA Studio'
    wb.properties.title = f'{name} skill development workflow'
    wb.properties.subject = 'Requirements, development steps, deliverables and skill acceptance'
    wb.properties.language = 'en-GB'
    for index, spec in enumerate(specs, 1):
        add_sheet(wb, index, spec)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output = OUTPUT_DIR / f'{name}-skill-development-workflow.xlsx'
    wb.save(output)
    wb.close()
    result = validate(output, specs)
    result['skill'] = name
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('specs', nargs='+', type=Path)
    args = parser.parse_args()
    results = [build_one(path) for path in args.specs]
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
