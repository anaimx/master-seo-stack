"""Offline B-only receipt and package integrity checks; no network or providers."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
ERRORS = []

def require(condition, message):
    if not condition:
        ERRORS.append(message)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

receipt = json.loads((ROOT / 'verification/b-receipts.json').read_text(encoding='utf-8'))
package = receipt['package_files']
require(len(package) == 30, 'Expected 30 B Markdown files')
require(len(receipt['skill_body_reviews']) == 23, 'Expected 23 body reviews')
require({r['feature_id'] for r in receipt['feature_reviews']} == {f'B{i:03}' for i in range(1, 84)}, 'B001-B083 coverage')
require({r['edge_id'] for r in receipt['edge_reviews']} == {f'B-E{i:02}' for i in range(1, 21)}, 'B-E01-B-E20 coverage')
for relative, expected in package.items():
    path = ROOT / relative
    require(path.is_file() and digest(path) == expected, 'Package hash: ' + relative)
    text = path.read_text(encoding='utf-8-sig')
    if path.name == 'SKILL.md':
        require(re.search(r'^name: ' + re.escape(path.parent.name) + r'$', text, re.M), 'Frontmatter: ' + relative)
        for marker in ['## Required inputs', '## Procedure', '## Output', '## Validation and missing data']:
            if path.parent.name == 'page-seo-audit' and marker == '## Required inputs':
                require('## Purpose and required inputs' in text, 'Input contract: ' + relative)
            else:
                require(marker in text, 'Contract ' + marker + ': ' + relative)
        require(bool(re.search(r'^1\. ', text, re.M)), 'Ordered procedure: ' + relative)
        require(not re.search(r'skill://|file:///|[A-Za-z]:[/\\]Users[/\\]|\b(?:pokemon|pikachu|gengar|golem|raichu|charizard|venusaur|blastoise)\b', text, re.I), 'Nonportable dependency: ' + relative)
    for link in re.findall(r'\[[^\]\n]+\]\(([^\s)]+)\)', text):
        if re.match(r'[a-z][a-z0-9+.-]*:', link, re.I) or link.startswith('#'):
            continue
        target = (path.parent / link.split('#')[0]).resolve()
        require(target.is_relative_to(ROOT.resolve()) and target.is_file(), 'Local reference: ' + relative)
manifest = '\n'.join(p + ' ' + h for p, h in sorted(package.items()))
require(hashlib.sha256(manifest.encode()).hexdigest() == receipt['package_manifest_sha256'], 'Package manifest hash')
require(len(receipt['cases']) == 12, 'Expected ten scenarios plus discovery and explicit')
names = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md'))
require(len(names) == 47, 'Expected 47 repository skills')
require(receipt['config_overlay']['skills']['includeSkills'] == names, 'Exact overlay allowlist')
isolation = json.loads((ROOT / receipt['isolation_evidence']).read_text(encoding='utf-8'))
require(digest(ROOT / receipt['isolation_evidence']) == receipt['isolation_evidence_sha256'], 'Isolation evidence hash')
require(isolation['original_rpc']['skill_commands'] != names, 'Original exposure correction missing')
require(isolation['corrected_rpc']['exact_repository_set'], 'Corrected command/advertisement set')
require(len(receipt['superseded_cases']) == 12, 'Preserved original cases')
for old in receipt['superseded_cases']:
    require(digest(ROOT / old['output']) == old['output_sha256'], 'Superseded output modified: ' + old['case'])
action_count = 0
for case in receipt['cases']:
    path = ROOT / case['output']
    original_case = next(c for c in receipt['superseded_cases'] if c['case'] == case['case'])
    original = json.loads((ROOT / original_case['output']).read_text(encoding='utf-8'))
    require(digest(path) == case['output_sha256'], 'Output hash: ' + case['case'])
    d = json.loads(path.read_text(encoding='utf-8'))
    require(d['prompt'] == original['prompt'], 'Original actual prompt changed: ' + case['case'])
    require(d['exit'] == 0, 'Native exit: ' + case['case'])
    require(digest(ROOT / d['fixture']) == d['input_sha256'], 'Input hash: ' + case['case'])
    require(d['skill_reference_hashes'] == package, 'Runtime package binding: ' + case['case'])
    require(d['package_unchanged_during_run'], 'Concurrent package change: ' + case['case'])
    require(d['semantic_review']['verdict'] == 'PASS', 'Semantic verdict: ' + case['case'])
    require(d['answer'].strip(), 'Missing answer: ' + case['case'])
    args = d['argv']
    require(args[args.index('--model') + 1] == '9router/cx/gpt-6.1-sol', 'Requested model: ' + case['case'])
    require(args[args.index('--thinking') + 1] == 'high', 'Requested effort: ' + case['case'])
    for flag in ['--offline', '--no-prewalk', '--no-session', '--no-tools', '--no-lsp', '--no-extensions', '--no-rules', '--no-context-files']:
        require(flag in args, 'Isolation ' + flag + ': ' + case['case'])
    require(args[args.index('--tools') + 1] == 'read', 'Tools: ' + case['case'])
    require(all(m.get('provider') == '9router' and m.get('model') == 'cx/gpt-6.1-sol' for m in d['observed_model_events']), 'Observed model: ' + case['case'])
    require(d['observed_model_events'], 'Missing model evidence: ' + case['case'])
    state = d['native_rpc']
    require(state['rpc_success'] and state['exact_repository_set'], 'Same-process native RPC: ' + case['case'])
    require(state['skill_commands'] == names == state['system_advertised_names'], 'Exact exposed set: ' + case['case'])
    require(state['top_level_tools'] == ['read'], 'Effective tools: ' + case['case'])
    require(state['thinkingLevel'] == state['configuredThinkingLevel'] == 'high', 'Effective effort: ' + case['case'])
    require(state['model'] == {'provider': '9router', 'id': 'cx/gpt-6.1-sol'}, 'Effective model: ' + case['case'])
    require(d['final_stop'] == 'stop', 'Final stop: ' + case['case'])
    counts = d['event_type_counts']
    require(counts['tool_execution_start'] == counts['tool_execution_end'] == len(d['actions']), 'Paired action count: ' + case['case'])
    for action in d['actions']:
        action_count += 1
        require(action['tool'] == 'read' and action['allowed'] and not action['is_error'], 'Action audit: ' + case['case'])
        p = action['resolved_repository_path']
        require(p == d['fixture'] or p in package or p in ['skills/' + s for s in receipt['skill_body_reviews']], 'Unexpected read: ' + case['case'] + ' ' + p)
        if p in package:
            require(action.get('returned_body_matches_source'), 'Returned skill/source mismatch: ' + case['case'] + ' ' + p)
    if case['case'] == 'discovery':
        require('internal-linking' not in d['prompt'] and 'skills/' not in d['prompt'] and 'skill://' not in d['prompt'], 'Discovery prompt leaked skill identity')
        require(d['actions'][0]['arguments']['path'] == 'skill://internal-linking', 'Discovery did not select repository skill')
    if case['case'] == 'explicit':
        require(d['prompt'].startswith('/skill:internal-linking '), 'Explicit invocation missing')
        require(len(d['loader_proof']) == 1, 'Expected actual custom loader event')
        proof = d['loader_proof'][0]
        require(proof['customType'] == 'skill-prompt' and proof['full_body_exact_match'], 'Loader expansion mismatch')
        source = (ROOT / 'skills/internal-linking/SKILL.md').read_bytes()
        body = re.sub(r'\A---\r?\n.*?\r?\n---\r?\n', '', source.decode(), count=1, flags=re.S).strip()
        require(hashlib.sha256(source).hexdigest() == proof['source_file_sha256'], 'Loader file hash')
        require(hashlib.sha256(body.encode()).hexdigest() == proof['body_sha256'], 'Loader body hash')
    require(not d.get('events'), 'Raw events retained: ' + case['case'])
require(action_count == receipt['actions_audited'] == 57, 'Action total')
for fixture_id, low in [(13, 1), (14, 5), (15, 9), (16, 13), (17, 17)]:
    matching = [c for c in receipt['cases'] if c['case'] == str(fixture_id)][0]
    data = json.loads((ROOT / matching['fixture']).read_text())
    require(isinstance(data['cases'], dict) and set(data['cases']) == {f'B-E{i:02}' for i in range(low, low + 4)}, 'Edge fixture IDs')
report = (ROOT / 'verification/b-review.md').read_text(encoding='utf-8')
require(all('### ' + name + ': PASS' in report for name in receipt['skill_body_reviews']), 'Report body verdicts')
require(all(f'**B{i:03} ' in report for i in range(1, 84)), 'Report feature verdicts')
print(json.dumps({'verdict': 'PASS' if not ERRORS else 'FAIL', 'B_markdown_files': len(package), 'body_reviews': 23, 'feature_rows': 83, 'edge_cases': 20, 'native_runs': 12, 'read_actions': action_count, 'errors': ERRORS, 'limits': 'B-only local structure, accepted output integrity and evidence binding; no whole-library or live-provider check'}, indent=2))
raise SystemExit(bool(ERRORS))
