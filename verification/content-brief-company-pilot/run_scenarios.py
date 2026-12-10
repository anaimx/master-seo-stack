"""Bounded native offline acceptance runs. Never imports expected grading criteria."""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import uuid

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODEL = "9router/cx/gpt-6.1-sol"
SYSTEM = """You are a content planning assistant. Apply the supplied standalone content-brief skill to the user's request. The scenario is offline: only the supplied skill directory and user inputs are available evidence. Read local conditional references only if relevant. Do not fetch URLs, search the web, run commands, publish, or access other files. Return your response directly in chat. You may ask conversational questions when the user's request calls for them. Do not discuss this test harness."""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def package_hashes(folder):
    return {str(p.relative_to(folder)).replace('\\', '/'): digest(p) for p in sorted(folder.rglob('*')) if p.is_file()}


def extract(raw):
    events, errors = [], []
    for number, line in enumerate(raw.splitlines(), 1):
        if not line.strip():
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            errors.append(number)
    messages = [e.get('message', {}) for e in events if e.get('type') == 'message_end' and e.get('message', {}).get('role') == 'assistant']
    text = '\n\n'.join(c.get('text', '') for m in messages for c in m.get('content', []) if c.get('type') == 'text')
    actions = [e for e in events if e.get('type') in ('tool_execution_start', 'tool_execution_end')]
    models = [{'provider': m.get('provider'), 'model': m.get('model'), 'stopReason': m.get('stopReason')} for m in messages]
    return text, actions, models, errors


def run_case(case_id, fixture, frozen, output):
    case_dir = output / case_id
    case_dir.mkdir(parents=True, exist_ok=False)
    session_id = str(uuid.uuid4())
    records = []
    with tempfile.TemporaryDirectory(prefix='content-brief-pilot-') as temporary:
        workspace = Path(temporary)
        skill = workspace / 'content-brief'
        shutil.copytree(frozen, skill)
        before = package_hashes(skill)
        turns = list(fixture['turns'])
        index = 0
        while index < len(turns):
            prompt = turns[index]
            argv = [shutil.which('omp') or 'omp', '--model', MODEL, '--thinking', 'high', '--service-tier', 'none', '--no-prewalk', '--auto-approve', '--approval-mode', 'yolo', '--no-skills', '--no-rules', '--no-context-files', '--no-extensions', '--no-tools', '--tools', 'read', '--no-lsp', '--offline', '--no-title', '--system-prompt', SYSTEM, '--mode', 'json', '-p', '--session-dir', str(case_dir / 'sessions'), '--max-time', '240']
            if index == 0:
                argv += ['--session-id', session_id, '@' + str(skill / 'SKILL.md'), prompt]
            else:
                argv += ['--resume', session_id, prompt]
            started = time.time()
            timed_out = False
            try:
                result = subprocess.run(argv, cwd=workspace, capture_output=True, timeout=270)
                stdout, stderr, exit_code = result.stdout, result.stderr, result.returncode
            except subprocess.TimeoutExpired as exc:
                # OMP's shorter --max-time bounds its own request before this host deadline.
                stdout, stderr, exit_code, timed_out = exc.stdout or b'', exc.stderr or b'', None, True
            stem = f'turn-{index + 1}'
            (case_dir / (stem + '.jsonl')).write_bytes(stdout)
            (case_dir / (stem + '.stderr.txt')).write_bytes(stderr)
            answer, actions, models, parse_errors = extract(stdout.decode('utf-8', errors='replace'))
            (case_dir / (stem + '.md')).write_text(answer, encoding='utf-8')
            record = {'case': case_id, 'turn': index + 1, 'prompt': prompt, 'argv': argv, 'session_id': session_id, 'started_unix': started, 'duration_seconds': round(time.time() - started, 3), 'exit_code': exit_code, 'host_timeout': timed_out, 'stdout': stem + '.jsonl', 'stdout_sha256': digest(case_dir / (stem + '.jsonl')), 'stdout_bytes': len(stdout), 'stderr': stem + '.stderr.txt', 'answer': stem + '.md', 'answer_sha256': digest(case_dir / (stem + '.md')), 'observed_models': models, 'actions': actions, 'json_parse_error_lines': parse_errors, 'package_hashes_before': before, 'package_hashes_after': package_hashes(skill)}
            records.append(record)
            (case_dir / 'receipt.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
            print(json.dumps({'case': case_id, 'turn': index + 1, 'exit': exit_code, 'answer_chars': len(answer), 'observed_models': models}), flush=True)
            if timed_out or exit_code or not answer.strip():
                break
            index += 1
    return {'case': case_id, 'turns': len(records), 'receipt': str(case_dir / 'receipt.json')}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cases', nargs='+', required=True)
    parser.add_argument('--attempt', required=True)
    args = parser.parse_args()
    fixtures = json.loads((HERE / 'fixtures.json').read_text(encoding='utf-8'))
    output = HERE / 'runs' / args.attempt
    output.mkdir(parents=True, exist_ok=False)
    frozen = output / 'candidate'
    shutil.copytree(ROOT / 'skills/content-brief', frozen)
    manifest = {'requested_model': MODEL, 'requested_thinking': 'high', 'requested_service_tier': 'none', 'candidate_hashes': package_hashes(frozen), 'fixture_sha256': digest(HERE / 'fixtures.json'), 'cases': args.cases, 'expected_criteria_exposed': False, 'isolation_limit': 'Read-only tools and supplied-instruction copy; not an OS filesystem/network sandbox. Personal rules, skills, context files, extensions, MCP and memory disabled by CLI flags. Existing native provider authentication retained in place.'}
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run_case, c, fixtures[c], frozen, output) for c in args.cases]
        results = [f.result() for f in futures]
    (output / 'summary.json').write_text(json.dumps(results, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
