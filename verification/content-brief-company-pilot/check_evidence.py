"""Validate saved pilot evidence; semantic verdicts are independently authored."""
import importlib.util
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = HERE / 'runs/final-01'
ERRORS = []


def require(value, message):
    if not value:
        ERRORS.append(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads((RUN / 'manifest.json').read_text(encoding='utf-8'))
fixtures = json.loads((HERE / 'fixtures.json').read_text(encoding='utf-8'))
require(manifest['fixture_sha256'] == digest(HERE / 'fixtures.json'), 'Fixture hash drift')
expected_hashes = manifest['candidate_hashes']
spec = importlib.util.spec_from_file_location('library_checker', ROOT / 'scripts/check_library.py')
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
skill_path = ROOT / 'skills/content-brief/SKILL.md'
relative = 'skills/content-brief/SKILL.md'
frontmatter, body = checker.parse_flat_frontmatter(skill_path.read_text(encoding='utf-8-sig'), relative, ERRORS)
require(frontmatter and frontmatter.get('name') == 'content-brief', 'Frontmatter identity')
checker.check_practical_sop_skill(ROOT, skill_path, body, relative, ERRORS)
documents = sorted((ROOT / 'skills/content-brief').rglob('*.md'))
documents += sorted(HERE.glob('*.md'))
documents += sorted((ROOT / 'examples/content-brief-company-pilot').glob('*.md'))
for path in documents:
    text = path.read_text(encoding='utf-8-sig')
    checker.check_portability(text, path.relative_to(ROOT).as_posix(), ERRORS)
    require(not checker.strip_code_fences(text)[1], 'Unclosed fence: ' + str(path))
    require(all(line == line.rstrip() for line in text.splitlines()), 'Trailing whitespace: ' + str(path))
canonical_hashes = {relative: checker.canonical_lf_sha256(ROOT / 'skills/content-brief' / relative) for relative in expected_hashes}
for relative, expected in expected_hashes.items():
    require(digest(RUN / 'candidate' / relative) == expected, 'Frozen candidate drift: ' + relative)
    require(digest(ROOT / 'skills/content-brief' / relative) == expected, 'Current candidate drift: ' + relative)
turn_count = 0
observed = []
for case in manifest['cases']:
    folder = RUN / case
    receipts = json.loads((folder / 'receipt.json').read_text(encoding='utf-8'))
    require(len(receipts) == len(fixtures[case]['turns']), 'Missing turns: ' + case)
    session_ids = set()
    for turn in receipts:
        turn_count += 1
        session_ids.add(turn['session_id'])
        tag = case + '/' + str(turn['turn'])
        require(turn['exit_code'] == 0 and not turn['host_timeout'], 'Unsuccessful native exit: ' + tag)
        require(turn['prompt'] == fixtures[case]['turns'][turn['turn'] - 1], 'Prompt mismatch: ' + tag)
        require(turn['package_hashes_before'] == turn['package_hashes_after'] == expected_hashes, 'Run candidate mismatch: ' + tag)
        require(turn['json_parse_error_lines'] == [], 'Malformed raw JSONL: ' + tag)
        require(digest(folder / turn['stdout']) == turn['stdout_sha256'], 'Raw transcript drift: ' + tag)
        require(digest(folder / turn['answer']) == turn['answer_sha256'], 'Answer drift: ' + tag)
        require((folder / turn['answer']).read_text(encoding='utf-8').strip(), 'Empty answer: ' + tag)
        models = turn['observed_models']
        require(models and all(m == {'provider': '9router', 'model': 'cx/gpt-6.1-sol', 'stopReason': 'stop'} for m in models), 'Observed model/stop: ' + tag)
        require(not turn['actions'], 'Unexpected action: ' + tag)
        argv = turn['argv']
        require(argv[argv.index('--tools') + 1] == 'read', 'Tools configuration: ' + tag)
        require(argv[argv.index('--thinking') + 1] == 'high', 'Effort configuration: ' + tag)
        require(all(flag in argv for flag in ['--no-tools', '--no-skills', '--no-rules', '--no-context-files', '--no-extensions', '--no-lsp', '--offline', '--no-prewalk', '--auto-approve']), 'Isolation flags: ' + tag)
        require(str(HERE / 'acceptance-plan.md') not in '\n'.join(argv), 'Evaluator plan exposed: ' + tag)
    require(len(session_ids) == 1, 'Guided continuity: ' + case)
    files = list((folder / 'sessions').glob('*.jsonl'))
    require(len(files) == 1, 'Native session count: ' + case)
    events = [json.loads(line) for line in files[0].read_text(encoding='utf-8').splitlines() if line.strip()]
    levels = [e['thinkingLevel'] for e in events if e.get('type') == 'thinking_level_change']
    require(levels and all(x == 'high' for x in levels), 'Observed native thinking: ' + case)
    tiers = [e['serviceTier'] for e in events if e.get('type') == 'service_tier_change']
    require(tiers and all(x is None for x in tiers), 'Observed native tier omitted: ' + case)
    users = [e['message'] for e in events if e.get('type') == 'message' and e.get('message', {}).get('role') == 'user']
    require(len(users) == len(fixtures[case]['turns']), 'Saved conversation user turns: ' + case)
    first = '\n'.join(c.get('text', '') for c in users[0]['content'])
    require((RUN / 'candidate/SKILL.md').read_text(encoding='utf-8') in first.replace('\r\n', '\n'), 'Full standalone skill not present: ' + case)
    require('Independent content-brief company pilot acceptance plan' not in first, 'Expected criteria leaked: ' + case)
    observed.append({'case': case, 'turns': len(receipts), 'native_thinking': levels, 'native_service_tier': tiers})
source = (RUN / 'A-no-question/turn-1.md').read_text(encoding='utf-8')
sample = (ROOT / 'examples/content-brief-company-pilot/best-cat-food-in-malaysia.md').read_text(encoding='utf-8')
require(sample.endswith(source), 'Sample differs from observed response')
require('No live SERP or products were validated.' in sample, 'Sample missing scope notice')
grading = json.loads((HERE / 'grading.json').read_text(encoding='utf-8'))
require(set(grading['cases']) == set(manifest['cases']), 'Semantic coverage mismatch')
require(all(v['verdict'] in ('PASS', 'FAIL', 'NOT CHECKED') and v['criteria'] for v in grading['cases'].values()), 'Missing semantic criteria')
result = {'verdict': 'PASS' if not ERRORS else 'FAIL', 'native_cases': len(observed), 'native_turns': turn_count, 'observed': observed, 'candidate_raw_sha256': expected_hashes, 'candidate_canonical_lf_sha256': canonical_hashes, 'structural_documents': len(documents), 'semantic_verdicts': {k: v['verdict'] for k, v in grading['cases'].items()}, 'errors': ERRORS, 'limits': 'Integrity, scoped structural and native model/configuration evidence only. Semantic grading is independent manual review; no live research, native skill discovery or cross-client proof. Configuration events do not prove upstream execution of reasoning or priority.'}
(HERE / 'evidence-check.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
raise SystemExit(bool(ERRORS))
