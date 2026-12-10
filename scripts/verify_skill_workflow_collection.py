"""Verify saved workbook specifications, source inventory and rendered text."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

from openpyxl import load_workbook
from build_skill_workflow_collection import ROOT, OUTPUT_DIR, SPEC_DIR
from build_content_brief_workbook import validate

PREVIEW = ROOT / 'deliverables/skill-workflows/previews'


def normalized(value: object) -> str:
    return re.sub(r'\s+', '', unicodedata.normalize('NFKC', str(value)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    expected = {p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')} - {'content-brief'}
    paths = sorted(SPEC_DIR.glob('*.json'))
    assert {p.stem for p in paths} == expected
    workbook_names = {p.name for p in OUTPUT_DIR.glob('*.xlsx')}
    accepted_brief = 'content-brief-skill-development-plan-v2.xlsx'
    assert workbook_names - {accepted_brief} == {n + '-skill-development-workflow.xlsx' for n in expected}
    if accepted_brief in workbook_names:
        assert (OUTPUT_DIR / accepted_brief).read_bytes() == (ROOT / 'deliverables/content-brief' / accepted_brief).read_bytes()
    records = []
    for path in paths:
        data = json.loads(path.read_text(encoding='utf-8-sig'))
        name = data['skill']
        assert path.stem == name
        assert f'skills/{name}/SKILL.md' in [p.replace('\\', '/') for p in data['source_files_read']]
        for source in data['source_files_read']:
            local = (ROOT / source).resolve()
            assert local.is_relative_to(ROOT.resolve()) and local.is_file(), source
        specs = [(s['name'], s['title'], s['note'], s['headers'], s['rows'], s['widths']) for s in data['sheets']]
        workbook = OUTPUT_DIR / f'{name}-skill-development-workflow.xlsx'
        result = validate(workbook, specs)
        assert result['public_hyperlinks'] > 0
        text = '\n'.join(str(v) for s in specs for row in s[4] for v in row)
        assert 'SEO lead' not in text
        assert 'SEO specialist' in text
        assert not any(term in text.casefold() for term in ('guaranteed ranking', 'private research withheld', 'all tests passed'))
        digest = hashlib.sha256(workbook.read_bytes()).hexdigest()
        record = {'skill': name, 'workbook': workbook.relative_to(ROOT).as_posix(), 'sha256': digest, 'roundtrip': 'PASS', 'source_files': len(data['source_files_read']), 'links': result['public_hyperlinks']}
        if args.render:
            import pymupdf
            PREVIEW.mkdir(parents=True, exist_ok=True)
            profile = (ROOT / '.tmp/workflows/lo-verify').as_uri()
            command = ['C:/Program Files/LibreOffice/program/soffice.exe', f'-env:UserInstallation={profile}', '--headless', '--convert-to', 'pdf', '--outdir', str(PREVIEW), str(workbook)]
            subprocess.run(command, check=True, capture_output=True, timeout=40)
            pdf_path = PREVIEW / (workbook.stem + '.pdf')
            pdf = pymupdf.open(pdf_path)
            text = normalized(''.join(p.get_text() for p in pdf))
            missing = [(s[0], row[0], str(value)) for s in specs for row in s[4] for value in row if not str(value).startswith('https://') and normalized(value) not in text]
            assert not missing, (name, missing)
            assert hashlib.sha256(workbook.read_bytes()).hexdigest() == digest
            # Compact visual contact sheet of every rendered page for later inspection.
            from PIL import Image, ImageOps, ImageDraw
            thumbs = []
            for i, page in enumerate(pdf):
                pix = page.get_pixmap(matrix=pymupdf.Matrix(0.65, 0.65))
                image = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
                canvas = Image.new('RGB', (image.width, image.height + 24), 'white')
                canvas.paste(image, (0, 24))
                ImageDraw.Draw(canvas).text((8, 4), f'{name} page {i + 1}', fill='black')
                thumbs.append(canvas)
            width = max(i.width for i in thumbs)
            contact = Image.new('RGB', (width * min(2, len(thumbs)), max(i.height for i in thumbs) * ((len(thumbs) + 1) // 2)), '#e3e3e3')
            for i, image in enumerate(thumbs):
                contact.paste(image, ((i % 2) * width, (i // 2) * max(t.height for t in thumbs)))
            contact.save(PREVIEW / f'{name}-contact.png')
            record.update({'rendered_pages': len(pdf), 'missing_cells': 0, 'render': 'PASS'})
            pdf.close()
        records.append(record)
        print(json.dumps(record), flush=True)
    receipt = {'count': len(records), 'skills': records, 'limits': 'Workbook source/readback/render verification, not new skill execution, client compatibility or SEO outcome proof.'}
    (ROOT / 'deliverables/skill-workflows/verification.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
