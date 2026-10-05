#!/usr/bin/env python3
"""Readonly structural checks; never semantic approval, consent proof or dispatch control."""
import argparse
import json
from pathlib import Path, PurePosixPath
from urllib.parse import urlparse


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def records(data, key):
    rows = data.get(key)
    require(isinstance(rows, list), f'{key}: expected array')
    result = {}
    for row in rows:
        require(isinstance(row, dict) and text(row.get('id')), f'{key}: missing record ID')
        require(row['id'] not in result, f'{key}: duplicate ID')
        result[row['id']] = row
    return result


def contained_markdown(root, relative):
    require(text(relative) and '\\' not in relative, 'section path: invalid')
    path = PurePosixPath(relative)
    require(not path.is_absolute() and '..' not in path.parts and path.suffix == '.md',
            'section path: must be contained relative Markdown')
    require(relative == path.as_posix(), 'section path: must use canonical relative spelling')
    current = root
    for part in path.parts:
        current = current / part
        require(not current.is_symlink(), 'section path: symlinks forbidden')
    require(current.is_file() and current.stat().st_size > 0, 'section path: missing/empty file')


def validate(root):
    root = Path(root)
    require(root.is_dir() and not root.is_symlink(), 'package: expected real directory')
    root = root.resolve()
    ledger = root / 'research.json'
    require(ledger.is_file() and not ledger.is_symlink(), 'ledger: missing or symlink')
    require(ledger.stat().st_size <= 2_000_000, 'ledger: exceeds 2 MB')
    data = json.loads(ledger.read_text(encoding='utf-8'))
    require(isinstance(data, dict), 'ledger: expected object')
    require(type(data.get('schema_version')) is int and data['schema_version'] == 2, 'schema version')
    require(data.get('status') in {'delivered', 'limited'}, 'status: not legacy acceptance')
    require(text(data.get('topic')) and text(data.get('scope_date')), 'topic/date missing')
    for entry in ('overview.md', 'index.md'):
        contained_markdown(root, entry)

    policy = data.get('provider_policy')
    require(isinstance(policy, dict), 'provider policy missing')
    native_host = policy.get('native_host')
    require(native_host in {'codex', 'claude'}, 'native host: unsupported')
    external = policy.get('external_providers_authorized_at_start')
    require(isinstance(external, list) and all(isinstance(p, str) and p in {'codex', 'claude'} and p != native_host for p in external),
            'external provider authorization list')
    require(len(external) == len(set(external)), 'external provider: duplicate authorization')
    authorization = policy.get('opening_authorization')
    require(isinstance(authorization, str), 'opening authorization types')
    require(text(authorization) if external else authorization == '', 'opening authorization record')
    allowed_providers = {'native_' + native_host, *external}
    dispatches = records(data, 'dispatches')
    for row in dispatches.values():
        require(row.get('provider') in allowed_providers,
                'dispatch: provider not native or initially authorized')
        require(text(row.get('role')) and text(row.get('requested_model')), 'dispatch: role/model')
        require(row.get('effort') in {'low', 'medium', 'high'}, 'dispatch: unsupported effort')
        actual = row.get('actual_model')
        require(text(actual) or (actual is None and text(row.get('fallback_reason'))),
                'dispatch: actual model or telemetry explanation required')
    budget = data.get('budget')
    require(isinstance(budget, dict), 'budget missing')
    for key in ('worker_calls_limit', 'research_tool_calls_limit', 'research_tool_calls_used'):
        require(type(budget.get(key)) is int and budget[key] >= 0, 'budget: nonnegative integer required')
    require(len(dispatches) <= budget['worker_calls_limit'], 'budget: recorded worker limit exceeded')
    require(budget['research_tool_calls_used'] <= budget['research_tool_calls_limit'],
            'budget: recorded research-tool limit exceeded')

    sources = records(data, 'sources')
    for row in sources.values():
        require(all(text(row.get(k)) for k in ('url', 'title', 'date_version', 'family')), 'source metadata')
        url = urlparse(row['url'])
        require((url.scheme in {'http', 'https'} and bool(url.netloc)) or
                (url.scheme == 'supplied' and text(row['url'][len('supplied:'):])), 'source URL/locator')
        require(row.get('access') in {'full', 'partial', 'snippet'}, 'source access')
    claims = records(data, 'claims')
    for row in claims.values():
        require(row.get('kind') in {'fact', 'inference', 'recommendation'} and text(row.get('text')),
                'claim kind/text')
        require(type(row.get('consequential')) is bool and type(row.get('checked')) is bool, 'claim booleans')
        citations = row.get('citations')
        require(isinstance(citations, list), 'claim citations')
        require(citations or not row['consequential'], 'consequential claim: no evidence')
        for citation in citations:
            require(isinstance(citation, dict) and citation.get('source_id') in sources and
                    text(citation.get('locator')), 'citation: missing source or precise locator')
    questions = records(data, 'questions')
    require(any(q.get('priority') == 'essential' for q in questions.values()), 'essential coverage missing')
    for row in questions.values():
        require(row.get('priority') in {'essential', 'supplementary'} and text(row.get('question')),
                'question priority/text')
        require(row.get('status') in {'covered', 'gapped', 'out_of_scope'}, 'question status')
        refs = row.get('claim_ids')
        require(isinstance(refs, list) and all(isinstance(ref, str) and ref in claims for ref in refs),
                'question: dangling claim')
        if row['status'] == 'covered':
            require(bool(refs), 'covered question: no supporting claims')
        else:
            require(text(row.get('gap')), 'question: gap/scope explanation missing')
        if row['priority'] == 'essential' and row['status'] == 'out_of_scope':
            require(text(row.get('scope_authority')), 'essential exclusion: owner authority locator required')

    sections = data.get('sections')
    require(isinstance(sections, list) and bool(sections), 'technical sections missing')
    paths, essential_modules = set(), set()
    for row in sections:
        require(isinstance(row, dict), 'section: expected object')
        contained_markdown(root, row.get('path'))
        require(row['path'] not in paths and row['path'] not in {'overview.md', 'index.md'},
                'section: duplicate or entry point used as technical module')
        paths.add(row['path'])
        require(row.get('priority') in {'essential', 'supplementary'}, 'section priority')
        refs = row.get('question_ids')
        require(isinstance(refs, list) and bool(refs) and
                all(isinstance(ref, str) and ref in questions for ref in refs), 'section: question links')
        if row['priority'] == 'essential':
            essential_modules.update(refs)
    for row in questions.values():
        if row['priority'] == 'essential' and row['status'] == 'covered':
            require(row['id'] in essential_modules, 'covered essential question: no essential module')

    reviews = data.get('reviews')
    require(isinstance(reviews, dict) and isinstance(reviews.get('unresolved'), list), 'reviews missing')
    require(all(text(item) for item in reviews['unresolved']), 'unresolved review items')
    for key in ('critic_dispatch_id', 'citation_dispatch_id'):
        ref = reviews.get(key)
        require(ref is None or (isinstance(ref, str) and ref in dispatches), 'review: dangling dispatch')
        if ref is not None:
            allowed = {'critic', 'critic_and_citation'} if key == 'critic_dispatch_id' else {'citation_checker', 'critic_and_citation'}
            require(dispatches[ref]['role'] in allowed, 'review: dispatch role mismatch')
    if data['status'] == 'delivered':
        require(not reviews['unresolved'], 'delivered: unresolved consequential review')
        require(all(reviews.get(key) is not None for key in ('critic_dispatch_id', 'citation_dispatch_id')),
                'delivered: independent review missing')
        require(all(not c['consequential'] or c['checked'] for c in claims.values()),
                'delivered: consequential claim unchecked')
        require(all(q['status'] != 'gapped' for q in questions.values() if q['priority'] == 'essential'),
                'delivered: essential coverage gap')
    return {'status': 'PASS', 'scope': 'structure only; not semantic truth, consent or dispatch enforcement',
            'questions': len(questions), 'claims': len(claims), 'sources': len(sources), 'sections': len(sections)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package_directory')
    args = parser.parse_args()
    try:
        print(json.dumps(validate(args.package_directory)))
    except (ValueError, OSError, TypeError, KeyError) as error:
        parser.exit(1, f'FAIL: {error}\n')


if __name__ == '__main__':
    main()
