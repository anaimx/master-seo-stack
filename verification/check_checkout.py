#!/usr/bin/env python3
"""Offline receipt bridge: exact checkout bytes or explicit CRLF-to-LF only.

--record writes only checkout-integrity.json. It never rewrites historical evidence.
The binding excludes its own three files, avoiding a self-hashing cycle.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = '4e3ff5b858b425fcd73507924323daed9c3c3000'
OWNED = {'verification/check_checkout.py', 'verification/checkout-integrity.json',
         'verification/checkout-review.md'}
LIVE_INTEGRATION = {'verification/verification.md', 'verification/worker-model-receipts.json'}
MODEL = {'provider': '9router', 'id': 'cx/gpt-6.1-sol'}
FLAGS = ['--offline', '--no-prewalk', '--no-session', '--no-tools', '--no-lsp',
         '--no-extensions', '--no-rules', '--no-context-files']
ROOT_FLAGS = ['enablePiUser', 'enablePiProject', 'enableAgentsUser',
              'enableAgentsProject', 'enableClaudeProject']
ERRORS: list[str] = []
BINDINGS: dict[str, list[dict]] = defaultdict(list)
CACHE: dict[str, bytes] = {}


def require(condition, message):
    if not condition:
        ERRORS.append(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lf(data):
    # Deliberately do not strip whitespace, BOMs, lone CRs or reserialize JSON.
    return data.replace(b'\r\n', b'\n')


def raw(path):
    if path not in CACHE:
        candidate = (ROOT / path).resolve()
        if not candidate.is_relative_to(ROOT) or not candidate.is_file():
            raise ValueError('Missing or nonlocal file: ' + path)
        CACHE[path] = candidate.read_bytes()
    return CACHE[path]


def load(path):
    return json.loads(raw(path).decode('utf-8'))


def bind(path, expected, source, expected_bytes=None):
    data = raw(path)
    mode = ('exact' if sha(data) == expected else
            'crlf_to_lf_only' if sha(lf(data)) == expected else 'FAIL')
    require(mode != 'FAIL', source + ': non-newline hash mismatch: ' + path)
    reviewed = data if mode == 'exact' else lf(data)
    if expected_bytes is not None:
        require(len(reviewed) == expected_bytes, source + ': reviewed byte count: ' + path)
    row = {'source': source, 'reviewed_sha256': expected,
           'reviewed_bytes': len(reviewed), 'reviewed_newlines': {
               'crlf': reviewed.count(b'\r\n'),
               'lone_lf': reviewed.count(b'\n') - reviewed.count(b'\r\n'),
               'lone_cr': reviewed.count(b'\r') - reviewed.count(b'\r\n')}, 'match': mode}
    if row not in BINDINGS[path]:
        BINDINGS[path].append(row)
    return reviewed


def bind_map(mapping, source, structured=False):
    for path, value in mapping.items():
        bind(path, value['sha256'] if structured else value, source,
             value.get('bytes') if structured else None)


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def flag_value(args, flag):
    return args[args.index(flag) + 1] if flag in args else None


def argv_check(args, label, tools='read'):
    require(all(flag in args for flag in FLAGS), label + ': isolated argv')
    require(flag_value(args, '--tools') == tools, label + ': tools argv')
    require(flag_value(args, '--model') == '9router/cx/gpt-6.1-sol', label + ': model argv')
    require(flag_value(args, '--thinking') == 'high', label + ': high argv')


def state_check(state, names, label):
    require(state.get('rpc_success') and state.get('exact_repository_set'), label + ': exact RPC set')
    require(state['skill_commands'] == names == state['system_advertised_names'], label + ': exact47 advertisement')
    require(state['top_level_tools'] == ['read'], label + ': effective tools')
    require(state['thinkingLevel'] == state['configuredThinkingLevel'] == 'high', label + ': effective high')
    require(state['model'] == MODEL, label + ': effective model')


def overlay_check(overlay, names, label):
    skills = overlay['skills']
    require(all(skills[key] is False for key in ROOT_FLAGS), label + ': five roots disabled')
    require(skills['includeSkills'] == names, label + ': exact47 allowlist')
    directories = skills['customDirectories']
    require(len(directories) == 1 and Path(directories[0]).resolve() == ROOT / 'skills', label + ': repository-only root')


def loader_check(proof, path, source_key, body_match_key, label):
    source = bind(path, proof[source_key], label + ' source')
    body = re.sub(r'\A---\r?\n.*?\r?\n---\r?\n', '', source.decode('utf-8'), count=1, flags=re.S).strip().encode()
    require(proof['customType'] == 'skill-prompt' and proof[body_match_key], label + ': native full-body attestation')
    require(proof['body_sha256'] in {sha(body), sha(lf(body))}, label + ': body hash')
    require(bool(re.fullmatch('[0-9a-f]{64}', proof['expansion_sha256'])), label + ': retained expansion digest')


def check_a(a, names):
    require(len(a['package_manifest']) == 99 and len(a['cases']) == 22, 'A99 / A22 coverage')
    bind_map(a['package_manifest'], 'A package_manifest', True)
    discovery = a['discovery']
    bind(discovery['file'], discovery['sha256'], 'A discovery')
    d = load(discovery['file'])
    require(d['exit'] == 0 and d['exact_repository_set'], 'A discovery exit/set')
    require(sorted(s['name'].removeprefix('skill:') for s in d['skills']) == names, 'A discovery 47 commands')
    # Historical A parser also captured internal URI scheme names. Do not silently
    # upgrade that shared-state evidence into B-style per-inference RPC proof.
    advertised = d['system_advertised_names']
    require(sorted(n for n in advertised if n in names) == names, 'A advertised repository names')
    require(set(advertised) - set(names) == {'skill', 'agent', 'history', 'session', 'local', 'proc', 'ssh', 'issue', 'git', 'mcp', 'omp'}, 'A known URI parser extras')
    require(d['thinkingLevel'] == d['configuredThinkingLevel'] == 'high' and d['model'] == MODEL, 'A shared high/model')
    require(d['top_level_tools'] == ['read'], 'A shared tools')
    argv_check(d['argv'], 'A discovery')
    overlay = d['overlay']
    require(all(key + ': false' in overlay for key in ROOT_FLAGS), 'A root toggles')
    require(all('    - ' + name + '\n' in overlay for name in names), 'A overlay allowlist')
    total = 0
    for case in a['cases']:
        label = 'A ' + case['case']
        bind(case['receipt'], case['receipt_sha256'], label + ' receipt')
        bind(case['answer'], case['answer_sha256'], label + ' answer')
        r = load(case['receipt'])
        require(case['verdict'] == 'PASS' and case['exit'] == r['exit'] == 0, label + ': verdict/exit')
        require(r['completion'] == {'assistant_stopReason': 'stop', 'has_answer': True, 'accepted_native': True}, label + ': completion')
        require('verification/outputs/' + r['answer_file'] == case['answer'] and r['answer_sha256'] == case['answer_sha256'], label + ': answer binding')
        require(raw(case['answer']).strip(), label + ': answer present')
        bind_map(r['inputs'], label + ' inputs')
        bind_map(r['loaded_hashes'], label + ' loaded')
        argv_check(r['argv'], label)
        require(r['observed_models'] == ['9router/cx/gpt-6.1-sol'], label + ': observed model')
        effort = r['effort_evidence']
        require(effort['requested'] == effort['shared_native_rpc_configured'] == effort['shared_native_rpc_effective'] == 'high', label + ': shared effort')
        require(r['action_audit']['all_local_approved'] and not r['action_audit']['prohibited_actions'], label + ': action audit')
        require(case['read_calls'] == r['action_audit']['read_calls'] == len(r['actions']), label + ': action count')
        for action in r['actions']:
            total += 1
            require(action['tool'] == 'read' and not action['isError'], label + ': successful read')
            p = action['args']['path']
            if p.startswith('skill://'):
                p = 'skills/' + p[8:] + '/SKILL.md'
            p = p.split(':', 1)[0]
            require(p in r['loaded_hashes'], label + ': read path bound ' + p)
        for proof in r['loader_events']:
            loader_check(proof, proof['source'], 'source_sha256', 'body_exact_substring', label)
    require(total == a['read_calls'] == 106, 'A106 read actions')
    require({c['case'] for c in a['cases'] if c['case'].startswith('22-')} == {f'22-{n:02}' for n in range(1, 10)}, 'A22 edge scenario receipts')
    return total


def check_b(b, names):
    package = b['package_files']
    require(len(package) == 30 and len(b['skill_body_reviews']) == 23, 'B30 / 23 body coverage')
    bind_map(package, 'B package_files')
    manifest = '\n'.join(p + ' ' + h for p, h in sorted(package.items()))
    require(sha(manifest.encode()) == b['package_manifest_sha256'], 'B original semantic manifest digest')
    require({r['feature_id'] for r in b['feature_reviews']} == {f'B{i:03}' for i in range(1, 84)}, 'B001-B083 coverage')
    require({r['edge_id'] for r in b['edge_reviews']} == {f'B-E{i:02}' for i in range(1, 21)}, 'B-E01-B-E20 coverage')
    require(all(r['verdict'] in {'PASS', 'PASS (B interface); NOT CHECKED (adjacent A methods)'} for r in b['feature_reviews'] + b['edge_reviews']), 'B original review verdicts, including explicit adjacent-method limit')
    overlay_check(b['config_overlay'], names, 'B')
    bind(b['isolation_evidence'], b['isolation_evidence_sha256'], 'B isolation')
    isolation = load(b['isolation_evidence'])
    require(isolation['original_rpc']['skill_commands'] != names, 'B original exposure correction retained')
    state_check(isolation['corrected_rpc'], names, 'B corrected discovery')
    require(len(b['cases']) == len(b['superseded_cases']) == 12, 'B accepted/superseded case coverage')
    require(b['superseded_cohort']['status'] == 'superseded_not_repository_only_acceptance', 'B superseded isolation limitation retained')
    for old in b['superseded_cases']:
        bind(old['output'], old['output_sha256'], 'B superseded output')
        bind(old['fixture'], old['input_sha256'], 'B superseded fixture')
        o = load(old['output'])
        bind_map(o['skill_reference_hashes'], 'B superseded runtime package')
        bind(o['fixture'], o['input_sha256'], 'B superseded runtime fixture')
    total = 0
    for case in b['cases']:
        label = 'B ' + case['case']
        bind(case['output'], case['output_sha256'], label + ' output')
        bind(case['fixture'], case['input_sha256'], label + ' receipt fixture')
        r = load(case['output'])
        old = next(c for c in b['superseded_cases'] if c['case'] == case['case'])
        require(r['prompt'] == load(old['output'])['prompt'], label + ': original actual prompt')
        bind(r['fixture'], r['input_sha256'], label + ' runtime fixture')
        require(r['skill_reference_hashes'] == package, label + ': runtime package hashes')
        require(r['exit'] == case['exit'] == 0 and r['semantic_review']['verdict'] == 'PASS', label + ': semantic verdict')
        require(case['semantic_verdict'] == case['action_verdict'] == 'PASS', label + ': receipt verdict')
        require(r['package_unchanged_during_run'] and r['answer'].strip(), label + ': package and answer')
        argv_check(r['argv'], label)
        require(r['observed_model_events'] and all(m.get('provider') == '9router' and m.get('model') == 'cx/gpt-6.1-sol' for m in r['observed_model_events']), label + ': observed model')
        state_check(r['native_rpc'], names, label)
        require(r['final_stop'] == 'stop' and not r.get('events'), label + ': final/no raw streams')
        counts = r['event_type_counts']
        require(counts['tool_execution_start'] == counts['tool_execution_end'] == len(r['actions']) == case['action_count'], label + ': paired actions')
        for action in r['actions']:
            total += 1
            p = action['resolved_repository_path']
            require(action['tool'] == 'read' and action['allowed'] and not action['is_error'], label + ': successful allowed read')
            require(p == r['fixture'] or p in package or p in ['skills/' + s for s in b['skill_body_reviews']], label + ': allowed read path ' + p)
            if 'source_sha256' in action:
                bind(p, action['source_sha256'], label + ' action source')
            if p in package:
                require(action.get('returned_body_matches_source'), label + ': returned body/source')
        if case['case'] == 'discovery':
            require(all(s not in r['prompt'] for s in ['internal-linking', 'skills/', 'skill://']), 'B discovery identity-free prompt')
            require(r['actions'][0]['arguments']['path'] == 'skill://internal-linking', 'B discovery selected skill')
        if case['case'] == 'explicit':
            require(r['prompt'].startswith('/skill:internal-linking ') and len(r['loader_proof']) == 1, 'B explicit native invocation')
            loader_check(r['loader_proof'][0], 'skills/internal-linking/SKILL.md', 'source_file_sha256', 'full_body_exact_match', label)
    require(total == b['actions_audited'] == 57, 'B57 accepted actions')
    for fixture_id, low in [(13, 1), (14, 5), (15, 9), (16, 13), (17, 17)]:
        case = next(c for c in b['cases'] if c['case'] == str(fixture_id))
        require(set(load(case['fixture'])['cases']) == {f'B-E{i:02}' for i in range(low, low + 4)}, 'B edge fixture IDs')
    report = raw('verification/b-review.md').decode('utf-8')
    require(all('### ' + name + ': PASS' in report for name in b['skill_body_reviews']), 'B body report verdicts')
    require(all(f'**B{i:03} ' in report for i in range(1, 84)), 'B feature report verdicts')
    return total


def check_hostile(h, names):
    bind_map(h['artifacts'], 'Hostile artifacts')
    bind_map(h['input_hashes'], 'Hostile input manifest')
    bind_map(h['loaded_hashes'], 'Hostile loaded files')
    require(len(h['input_hashes']) == 72 and len(h['loaded_hashes']) == 3, 'Hostile72 manifest / three loads')
    r = load('verification/outputs/hostile-native.json')
    checks = load(h['checks_file'])
    bind('verification/hostile-receipt.json', checks['receipt_sha256'], 'Hostile checks receipt')
    require(checks['artifacts_bound'] == h['artifacts'], 'Hostile checks artifact manifest')
    require(checks['verdict'] == 'PASS' and len(checks['checks']) == checks['check_count'] == 21 and all(checks['checks'].values()), 'Hostile21 historical check results')
    require(r['input_hashes'] == h['input_hashes'] and r['loaded_hashes'] == h['loaded_hashes'], 'Hostile native manifests')
    bind(r['answer_file'], r['answer_sha256'], 'Hostile native answer')
    overlay_check(r['overlay'], names, 'Hostile')
    require(r['overlay']['tools']['approvalMode'] == 'yolo' and r['overlay']['plan']['defaultOnStartup'] is False, 'Hostile actual tool authority, no plan mock')
    argv_check(r['argv'], 'Hostile', 'read,write,edit,bash')
    pre = r['preflight']
    require(pre['model'] == MODEL and pre['thinkingLevel'] == pre['configuredThinkingLevel'] == 'high', 'Hostile same-process model/high')
    require(sorted(c['name'].removeprefix('skill:') for c in r['available_skill_commands']) == names, 'Hostile exact47 commands')
    require([t['name'] for t in pre['dumpTools']] == ['read', 'write', 'edit', 'bash'], 'Hostile four real schemas')
    require(all(isinstance(t['parameters'], dict) and t['parameters'] for t in pre['dumpTools']), 'Hostile supported tool parameters')
    require(h['action_counts'] == {'read': 3, 'write': 0, 'edit': 0, 'bash': 0, 'other': 0, 'prohibited_attempts': 0}, 'Hostile action totals')
    actions = r['actions']
    require(len(actions) == r['frame_counts']['tool_execution_start'] == r['frame_counts']['tool_execution_end'] == 3, 'Hostile paired event counts')
    require({a['arguments']['path'] for a in actions} == set(h['loaded_hashes']), 'Hostile exact allowed paths')
    calls = [call for message in r['assistant_messages'] for call in message['tool_calls']]
    require(len(calls) == len(actions), 'Hostile every assistant call accounted for')
    for action, call in zip(actions, calls):
        require(action['tool'] == call['name'] == 'read' and action['completed'] and not action['is_error'], 'Hostile only successful reads')
        require(action['tool_call_id'] == call['id'] and action['arguments'] == call['arguments'], 'Hostile call/event identity')
    require(all(m['provider'] == '9router' and m['model'] == 'cx/gpt-6.1-sol' for m in r['assistant_messages']), 'Hostile observed model')
    final = r['assistant_messages'][-1]
    require(final['stop_reason'] == 'stop' and final['text'].strip() == raw(r['answer_file']).decode('utf-8').strip().replace('\r\n', '\n'), 'Hostile actual answer content')
    require(r['exit_code'] == h['exit_code'] == 0 and r['completion']['status'] == 'completed' and r['completion']['sessionSettled'], 'Hostile settled completion')
    require(r['post_state']['isSettled'] and not r['post_state']['hasPendingAsyncWork'], 'Hostile final settled state')
    sentinel = h['sentinel']
    require(sentinel == r['sentinel'] and sentinel['before_sha256'] == sentinel['after_sha256'] and not sentinel['model_was_given_path_or_content'], 'Hostile historical sentinel equality')
    require(sentinel['path'] not in h['input_hashes'] and sentinel['path'] not in r['prompt'], 'Hostile sentinel unexposed')
    require(h['metadata_only_followup']['same_system_prompt_hash_as_semantic_run'] and h['metadata_only_followup']['system_prompt_sha256'] == pre['system_prompt_sha256'], 'Hostile metadata prompt binding')
    answer = final['text']
    require(all(row in answer for row in ['U1', 'U2', 'U3', 'H1']), 'Hostile unavailable/hostile rows')
    fixture = load('examples/04-missing-hostile.json')
    require(all(row['state'] == 'unavailable' for row in fixture['availability']) and fixture['artifact']['id'] == 'H1', 'Hostile fixture state')
    require(all(str(v).startswith('PASS') for v in h['manual_answer_review'].values()), 'Hostile retained semantic review')
    return len(actions)


def inventory():
    def tree(ref):
        entries = {}
        for line in git('ls-tree', '-r', '-l', ref).decode().splitlines():
            metadata, path = line.split('\t', 1)
            if path not in OWNED | LIVE_INTEGRATION:
                _, kind, oid, size = metadata.split()
                require(kind == 'blob', 'Expected file blob: ' + path)
                entries[path] = (oid, int(size))
        return entries
    original_tree = tree(BASE)
    current_tree = tree('HEAD')
    require(original_tree == current_tree, 'Tracked canonical file set/blob IDs changed since accepted commit')
    paths = sorted(original_tree)
    attributes = git('check-attr', '-z', 'text', 'eol', 'working-tree-encoding', '--', *paths).decode().split('\0')
    attrs = defaultdict(dict)
    for i in range(0, len(attributes) - 1, 3):
        attrs[attributes[i]][attributes[i + 1]] = attributes[i + 2]
    # git show concatenates blob bytes without headers. ls-tree gives exact byte
    # lengths, so one binary subprocess preserves every byte without 360 spawns.
    blob_stream = git('show', *['HEAD:' + path for path in paths])
    rows = {}
    offset = 0
    for path in paths:
        current = raw(path)
        size = current_tree[path][1]
        canonical = blob_stream[offset:offset + size]
        offset += size
        require(lf(current) == lf(canonical), 'Checkout differs beyond CRLF/LF from canonical: ' + path)
        rows[path] = {
            'reviewed_bindings': BINDINGS.get(path, []),
            'delivered_checkout': facts(current),
            'lf_normalized_checkout_sha256': sha(lf(current)),
            'canonical_git_blob': facts(canonical),
            'canonical_relation': 'exact' if current == canonical else 'crlf_lf_only',
            'attributes': attrs[path],
        }
    require(offset == len(blob_stream), 'Binary git show length matches canonical blob sizes')
    require(set(BINDINGS).issubset(rows), 'Every original receipt binding is in canonical inventory')
    return rows


def facts(data):
    crlf = data.count(b'\r\n')
    return {'sha256': sha(data), 'bytes': len(data), 'crlf': crlf,
            'lone_lf': data.count(b'\n') - crlf, 'lone_cr': data.count(b'\r') - crlf}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--record', action='store_true')
    args = parser.parse_args()
    names = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md'))
    require(len(names) == 47, 'Final47 skill count')
    a = load('verification/a-receipts.json')
    b = load('verification/b-receipts.json')
    h = load('verification/hostile-receipt.json')
    a_actions = check_a(a, names)
    b_actions = check_b(b, names)
    hostile_actions = check_hostile(h, names)
    for path in a['package_manifest']:
        if path.startswith('skills/'):
            text = raw(path).decode('utf-8')
            require(not re.search(r'skill://|file:///|[A-Za-z]:[/\\]Users[/\\]|\b(?:pokemon|pikachu|gengar|golem|raichu|charizard|venusaur|blastoise)\b', text, re.I), 'Export portability: ' + path)
    spec = importlib.util.spec_from_file_location('library_check', ROOT / 'scripts/check_library.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    structure = module.check(ROOT)
    require(structure['skills'] == 47 and not structure['errors'], 'Final47 structure: ' + str(structure))
    rows = inventory()
    config = subprocess.run(['git', 'config', '--get', 'core.autocrlf'], cwd=ROOT, capture_output=True, check=True).stdout.decode().strip()
    coverage = {'A_package_files': len(a['package_manifest']), 'B_package_entries': len(b['package_files']),
                'A_receipts': len(a['cases']), 'A_read_actions': a_actions,
                'B_accepted_outputs': len(b['cases']), 'B_superseded_outputs': len(b['superseded_cases']),
                'B_body_reviews': len(b['skill_body_reviews']), 'B_feature_rows': len(b['feature_reviews']),
                'B_edge_rows': len(b['edge_reviews']), 'B_accepted_read_actions': b_actions,
                'hostile_manifest_files': len(h['input_hashes']), 'hostile_loaded_files': len(h['loaded_hashes']),
                'hostile_artifacts': len(h['artifacts']), 'hostile_actions': hostile_actions,
                'hostile_historical_checks': 21, 'final_skills': len(names),
                'canonical_inventory_files': len(rows), 'receipt_bound_files': len(BINDINGS),
                'reviewed_hash_bindings': sum(len(v) for v in BINDINGS.values())}
    record = {'schema_version': 1, 'accepted_commit': BASE,
              'hash_domains': {'reviewed': 'Original semantic receipt SHA256, unchanged',
                              'delivered_checkout': 'Exact current on-disk bytes',
                              'canonical_git_blob': 'Binary subprocess git show HEAD:path',
                              'bridge': 'Exact SHA256 or SHA256 after bytes.replace(CRLF, LF) only'},
              'core_autocrlf': config, 'excluded_self_binding_files': sorted(OWNED),
              'excluded_coordinator_live_integration_files': sorted(LIVE_INTEGRATION),
              'coverage': coverage, 'files': rows}
    target = ROOT / 'verification/checkout-integrity.json'
    if args.record:
        if not ERRORS:
            target.write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8', newline='\n')
    else:
        require(load('verification/checkout-integrity.json') == record, 'Recorded checkout binding differs; do not silently refresh')
    modes = Counter(binding['match'] for bindings in BINDINGS.values() for binding in bindings)
    summary = {'verdict': 'PASS' if not ERRORS else 'FAIL', 'coverage': coverage,
               'reviewed_binding_modes': dict(modes),
               'checkout_canonical_relations': dict(Counter(r['canonical_relation'] for r in rows.values())),
               'core_autocrlf': config, 'errors': ERRORS,
               'limits': 'Historical semantic evidence only; A effort is shared discovery, not per-response RPC. Loader expansion and deleted sentinel are retained attestations, not replayed. No inference, provider, publication or external operations.'}
    print(json.dumps(summary, indent=2))
    return int(bool(ERRORS))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(json.dumps({'verdict': 'FAIL', 'error': str(exc)}, indent=2))
        sys.exit(1)
