"""Upload authorized workbook files to the fixed, verified Drive collection."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

INTEGRATION = Path('C:/Users/ahmad/.omp/integrations/data-tools')
sys.path.insert(0, str(INTEGRATION))
import data_tools
from googleapiclient.http import MediaFileUpload

ROOT = Path(__file__).resolve().parents[1]
FOLDER = '1chgodHcUiv2Z7FdnJUrBndPPdMGJ0q0x'
PARENT = '1v0B10yON31tElf2gNZY28RBDdAmhwVPO'
MIME = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
RECEIPT = ROOT / 'deliverables/skill-workflows/drive-manifest.json'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', type=Path)
    args = parser.parse_args()
    paths = [path.resolve(strict=True) for path in args.files]
    if len({path.name for path in paths}) != len(paths):
        raise ValueError('Duplicate requested filenames')
    if any(path.suffix.lower() != '.xlsx' or path.name.startswith('~$') for path in paths):
        raise ValueError('Only actual Excel workbooks may be uploaded')
    drive = data_tools.service('B', 'drive', 'v3', ['https://www.googleapis.com/auth/drive'])
    folder = drive.files().get(fileId=FOLDER, fields='id,name,parents,capabilities(canAddChildren)').execute()
    owner = drive.files().get(fileId=PARENT, fields='id,name,owners(emailAddress)').execute()
    assert folder['name'] == 'Skill development workflows' and folder['parents'] == [PARENT]
    assert folder['capabilities']['canAddChildren']
    assert any(o.get('emailAddress') == 'naimonsere@gmail.com' for o in owner['owners'])
    existing = []
    token = None
    while True:
        page = drive.files().list(q=f"'{FOLDER}' in parents and trashed=false", pageSize=100, pageToken=token, fields='nextPageToken,files(id,name,mimeType,md5Checksum,parents,webViewLink)').execute()
        existing.extend(page.get('files', []))
        token = page.get('nextPageToken')
        if not token:
            break
    records = json.loads(RECEIPT.read_text(encoding='utf-8')) if RECEIPT.exists() else {'folder_id': FOLDER, 'parent_id': PARENT, 'folder_url': f'https://drive.google.com/drive/folders/{FOLDER}', 'files': []}
    by_name = {r['name']: r for r in records['files']}
    for path in paths:
        data = path.read_bytes()
        checksum = hashlib.md5(data).hexdigest()
        matches = [f for f in existing if f['name'] == path.name]
        if len(matches) > 1:
            raise ValueError(f'Duplicate Drive filename: {path.name}')
        if matches:
            result = matches[0]
            if result.get('md5Checksum') != checksum:
                raise ValueError(f'Existing Drive workbook differs; will not overwrite: {path.name}')
        else:
            result = drive.files().create(body={'name': path.name, 'mimeType': MIME, 'parents': [FOLDER]}, media_body=MediaFileUpload(str(path), mimetype=MIME, resumable=False), fields='id,name,mimeType,md5Checksum,parents,webViewLink').execute()
        verified = drive.files().get(fileId=result['id'], fields='id,name,mimeType,md5Checksum,parents,webViewLink,size').execute()
        assert verified['name'] == path.name and verified['parents'] == [FOLDER]
        assert verified['mimeType'] == MIME and verified['md5Checksum'] == checksum
        assert int(verified['size']) == len(data)
        verified['local_path'] = path.relative_to(ROOT).as_posix()
        verified['sha256'] = hashlib.sha256(data).hexdigest()
        by_name[path.name] = verified
        records['files'] = sorted(by_name.values(), key=lambda row: row['name'])
        RECEIPT.parent.mkdir(parents=True, exist_ok=True)
        RECEIPT.write_text(json.dumps(records, indent=2) + '\n', encoding='utf-8')
        print(json.dumps({'name': path.name, 'id': verified['id'], 'checksum': 'PASS', 'parent': 'PASS'}), flush=True)
    print(json.dumps({'verified_total': len(records['files']), 'folder_url': records['folder_url']}), flush=True)


if __name__ == '__main__':
    main()
