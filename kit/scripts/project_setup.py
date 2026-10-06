#!/usr/bin/env python3
"""Intenthera development setup. Preview, explicit application, read-only check.

Project-local only. No updater, remover, hooks, provider calls or auto-rollback.
Pause consuming/editing sessions: file preimage checks are not a global lock.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import uuid

SOURCE = Path(__file__).resolve().parents[1]
VERSION = '0.2.2-dev'
SKILLS = frozenset('setup-project delivery-workflow clarify-requirements clarify-and-record explore-options focused-research deep-technical-research prototype co-plan write-spec plan-tickets map-decisions domain-modeling module-design assess-architecture implement tdd debugging review-changes handoff writing-for-agents assess-code-quality refactor-for-clarity'.split())
GUIDANCE = frozenset(('START_HERE.md', 'CURRENT.md', 'RECORDS.md', 'TRACKER.md'))
EXPLICIT_ONLY = frozenset(('map-decisions', 'clarify-and-record', 'write-spec', 'plan-tickets', 'handoff', 'assess-architecture'))
REQUIRED_RESOURCES = frozenset(('runtime/codex.md', 'runtime/claude.md', 'LICENSES/LICENSE', 'LICENSES/THIRD_PARTY_NOTICES.md', 'LICENSES/Matt-Pocock-MIT.txt', 'LICENSES/Addy-Osmani-MIT.txt', 'skills/delivery-workflow/references/project-planning.md'))
LIMIT = 8 * 1024 * 1024
ENTRY = {'codex': 'AGENTS.md', 'claude': 'CLAUDE.md'}


class Conflict(Exception):
    """A refusal which must not be reported as successful setup."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encoded(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(',', ':')).encode()


def safe_parts(path: str) -> tuple[str, ...]:
    p = PurePosixPath(path)
    if not path or p.is_absolute() or any(x in ('', '.', '..') or not re.fullmatch(r'[A-Za-z0-9_.-]+', x) for x in path.split('/')):
        raise Conflict('Unsafe relative path: ' + repr(path))
    return p.parts


class Tree:
    """Directory-descriptor anchored reads/writes, without following symlinks."""

    def __init__(self, path: str, receiving: bool = False):
        if os.name != 'posix' or sys.version_info < (3, 11) or not hasattr(os, 'O_NOFOLLOW'):
            raise Conflict('This development setup needs macOS/Linux and Python 3.11+.')
        raw = PurePosixPath(path)
        if not raw.is_absolute() or '..' in raw.parts or any(ord(c) < 32 for c in path):
            raise Conflict('Supply an explicit absolute project path without traversal.')
        self.path = Path(path)
        if receiving and (self.path in (Path('/'), Path.home(), Path.home() / 'Documents', Path.home() / 'Downloads', SOURCE) or len(raw.parts) < 3):
            raise Conflict('Choose a specific receiving-project folder, not a broad folder or this kit.')
        fd = os.open('/', os.O_RDONLY | os.O_DIRECTORY)
        try:
            for part in raw.parts[1:]:
                aliases = [x for x in os.listdir(fd) if x.casefold() == part.casefold()]
                if aliases and aliases != [part]:
                    raise Conflict('Ambiguous path casing: ' + part)
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = nxt
        except BaseException:
            os.close(fd)
            raise
        self.fd = fd
        s = os.fstat(fd)
        self.identity = [s.st_dev, s.st_ino]

    def close(self):
        os.close(self.fd)

    def parent(self, path: str, create: bool = False):
        parts = safe_parts(path)
        fd = os.dup(self.fd)
        try:
            for index, part in enumerate(parts[:-1]):
                aliases = [x for x in os.listdir(fd) if x.casefold() == part.casefold()]
                if aliases and aliases != [part]:
                    raise Conflict('Ambiguous directory casing: ' + path)
                if create:
                    try:
                        os.mkdir(part, 0o700 if parts[:index + 1] == ('.intenthera', 'private') else 0o755, dir_fd=fd)
                        os.fsync(fd)
                    except FileExistsError:
                        pass
                nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                if parts[:index + 1] == ('.intenthera', 'private'):
                    info = os.fstat(nxt)
                    if stat.S_IMODE(info.st_mode) != 0o700 or info.st_uid != os.geteuid():
                        os.close(nxt)
                        raise Conflict('Private recovery directory permissions/owner changed.')
                os.close(fd)
                fd = nxt
            return fd, parts[-1]
        except BaseException:
            os.close(fd)
            raise

    def snapshot(self, path: str):
        try:
            fd, leaf = self.parent(path)
        except FileNotFoundError:
            return None
        try:
            aliases = [x for x in os.listdir(fd) if x.casefold() == leaf.casefold()]
            if aliases and aliases != [leaf]:
                raise Conflict('Ambiguous file casing: ' + path)
            try:
                s = os.stat(leaf, dir_fd=fd, follow_symlinks=False)
            except FileNotFoundError:
                return None
            if not stat.S_ISREG(s.st_mode) or s.st_nlink != 1 or s.st_size > LIMIT or stat.S_IMODE(s.st_mode) > 0o777:
                raise Conflict('Expected a bounded regular, unlinked file: ' + path)
            f = os.open(leaf, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
            with os.fdopen(f, 'rb') as stream:
                before = os.fstat(stream.fileno())
                if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns) != (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns):
                    raise Conflict('File changed before read: ' + path)
                data = stream.read(LIMIT + 1)
                after = os.fstat(stream.fileno())
            if len(data) > LIMIT or (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
                raise Conflict('File changed during read: ' + path)
            return {'sha256': digest(data), 'mode': stat.S_IMODE(after.st_mode), 'data': data}
        finally:
            os.close(fd)

    def write(self, path: str, data: bytes, mode: int, expected=None):
        observed = Tree(str(self.path))
        try:
            if observed.identity != self.identity:
                raise Conflict('Project root moved/replaced; preserve the incomplete operation.')
        finally:
            observed.close()
        fd, leaf = self.parent(path, create=True)
        temporary = '.intenthera-write-' + uuid.uuid4().hex
        try:
            f = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, mode, dir_fd=fd)
            with os.fdopen(f, 'wb') as stream:
                stream.write(data)
                stream.flush()
                os.fchmod(stream.fileno(), mode)
                os.fsync(stream.fileno())
            current = self.snapshot(path)
            if brief(current) != expected:
                raise Conflict('Preimage changed; preserve current work: ' + path)
            observed_parent, _ = self.parent(path)
            try:
                if (os.fstat(observed_parent).st_dev, os.fstat(observed_parent).st_ino) != (os.fstat(fd).st_dev, os.fstat(fd).st_ino):
                    raise Conflict('Containing directory changed; preserve current work: ' + path)
            finally:
                os.close(observed_parent)
            if expected is None:
                # Link is exclusive: unlike rename, it cannot overwrite a new file.
                os.link(temporary, leaf, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
                os.unlink(temporary, dir_fd=fd)
            else:
                os.replace(temporary, leaf, src_dir_fd=fd, dst_dir_fd=fd)
            os.fsync(fd)
            actual = self.snapshot(path)
            if brief(actual) != {'sha256': digest(data), 'mode': mode}:
                raise Conflict('Write readback failed: ' + path)
        finally:
            try:
                os.unlink(temporary, dir_fd=fd)
            except FileNotFoundError:
                pass
            os.close(fd)


def brief(snapshot):
    return None if snapshot is None else {k: snapshot[k] for k in ('sha256', 'mode')}


def checked_json(data: bytes):
    if len(data) > LIMIT:
        raise Conflict('JSON is too large.')
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise Conflict('Duplicate JSON key.')
            result[key] = value
        return result
    try:
        return json.loads(data, object_pairs_hook=pairs)
    except (UnicodeError, ValueError, TypeError) as exc:
        raise Conflict('Invalid or truncated JSON; preserve it for investigation.') from exc


def read_plan_file(path: str) -> bytes:
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > LIMIT:
            raise Conflict('Preview must be a bounded regular file, not a symlink/device/pipe.')
        data = stream.read(LIMIT + 1)
        after = os.fstat(stream.fileno())
        if (info.st_ino, info.st_size, info.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
            raise Conflict('Preview changed during read.')
        return data


def validate_native_marker(tree: Tree, relative: str) -> None:
    """Validate Claude-owned cache housekeeping without binding it as workflow."""
    parts = safe_parts(relative)
    if len(parts) != 2 or parts[0] != '.in_use' or not re.fullmatch(r'[1-9][0-9]*', parts[1]):
        raise Conflict('Unexpected native cache marker path: ' + relative)
    item = tree.snapshot(relative)
    if item is None or len(item['data']) > 512 or item['mode'] & 0o133:
        raise Conflict('Unsafe or changed native cache marker: ' + relative)
    marker = checked_json(item['data'])
    if (not isinstance(marker, dict) or set(marker) != {'pid', 'procStart'}
            or type(marker['pid']) is not int or marker['pid'] != int(parts[1])
            or not isinstance(marker['procStart'], str) or not 1 <= len(marker['procStart']) <= 256):
        raise Conflict('Invalid native cache marker: ' + relative)


def refuse_inventory_error(error: OSError) -> None:
    """An unenumerated directory cannot be treated as an empty source folder."""
    raise Conflict('Cannot inventory source directory: ' + str(error.filename)) from error


def payload():
    kit = SOURCE
    if not kit.is_dir() or kit.is_symlink():
        raise Conflict('Plugin package missing. Use the complete pinned plugin, not a script alone.')
    tree = Tree(str(SOURCE))
    files = {}
    try:
        for base, dirs, names in os.walk(kit, followlinks=False, onerror=refuse_inventory_error):
            directory = Path(base).relative_to(kit).parts
            if '.in_use' in directory and directory != ('.in_use',):
                raise Conflict('Native cache metadata must be at the plugin root.')
            if directory and directory[0] == '.in_use' and (len(directory) != 1 or dirs):
                raise Conflict('Nested directory in native cache metadata.')
            for name in dirs:
                if (Path(base) / name).is_symlink():
                    raise Conflict('Symlink in source kit.')
            for name in names:
                relative = (Path(base) / name).relative_to(kit).as_posix()
                parts = safe_parts(relative)
                top = parts[0]
                if top == '.in_use':
                    validate_native_marker(tree, relative)
                    continue
                allowed = (top in ('runtime', 'LICENSES') and len(parts) >= 2
                           or top == 'skills' and len(parts) >= 3 and parts[1] in SKILLS
                           or top == 'project' and len(parts) == 2 and parts[1] in GUIDANCE
                           or relative in ('plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json', 'scripts/project_setup.py', 'agents/intenthera-reviewer-a.md', 'agents/intenthera-reviewer-b.md'))
                if not allowed or '__pycache__' in parts or name.endswith(('.pyc', '.pyo')):
                    raise Conflict('Unexpected runtime path: ' + relative)
                item = tree.snapshot(relative)
                if item is None:
                    raise Conflict('Source disappeared during inventory: ' + relative)
                files[relative] = item['data']
        required = {'plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json', 'scripts/project_setup.py', 'agents/intenthera-reviewer-a.md', 'agents/intenthera-reviewer-b.md'} | {'skills/' + name + '/SKILL.md' for name in SKILLS} | {'project/' + name for name in GUIDANCE} | REQUIRED_RESOURCES | {'skills/' + name + '/agents/openai.yaml' for name in EXPLICIT_ONLY}
        if not required <= files.keys():
            raise Conflict('Incomplete runtime kit.')
        for name in EXPLICIT_ONLY:
            # These small, versioned native policies have one deliberately exact
            # shape. A permissive YAML interpretation must not bless a changed guard.
            if files['skills/' + name + '/agents/openai.yaml'] != b'policy:\n  allow_implicit_invocation: false\n':
                raise Conflict('Explicit-invocation policy mismatch: ' + name)
        for manifest_path in ('plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json'):
            manifest = checked_json(files[manifest_path])
            if not isinstance(manifest, dict) or manifest.get('name') != 'intenthera' or manifest.get('version') != VERSION:
                raise Conflict('Package manifest identity/version mismatch: ' + manifest_path)
        return files
    finally:
        tree.close()


def source_digest(files):
    """Content binding survives cache relocation; every consumed file is included."""
    return digest(encoded({p: digest(b) for p, b in sorted(files.items())}))


def git_environment():
    # Caller Git routing/config variables must not redirect the privacy checks.
    env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0', GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull, LC_ALL='C')
    return env


def git_private_guard(root: Tree):
    env = git_environment()
    command = ['git', '-C', str(root.path), '-c', 'core.fsmonitor=false', 'ls-files', '-z', '--', '.intenthera/private', '.intenthera/state.json']
    result = subprocess.run(command, env=env, capture_output=True)
    if result.returncode == 0 and result.stdout:
        raise Conflict('Private recovery paths are already tracked in Git. Resolve this before setup.')
    if result.returncode != 0 and b'not a git repository' not in result.stderr:
        raise Conflict('Could not establish Git recovery exclusion; inspect Git access first.')


def pointer(host: str, mode: str) -> bytes:
    return (f'\n\n<!-- Intenthera {VERSION} -->\n'
            '# Intenthera project workflow\n\n'
            'Start every new or resumed task at `.intenthera/project/START_HERE.md`.\n'
            f'This session uses the {host} adapter from the actually loaded Intenthera plugin.\n'
            'Use the plugin skills and resources, not similarly named global or project-local copies.\n'
            'Follow existing project safety, authority and data rules. Installation is not approval to change this project.\n'
            + ('Existing workflow integration is pending: inspect conflicts and obtain the owner decision before relying on conflicting routes.\n' if mode == 'adapt' else 'Before acting, read `.intenthera/project/RETAINED_POLICIES.md`; these explicitly retained mandatory project policies remain owner constraints.\n')).encode()


def fixed_data(hosts: list[str], mode: str, retained: bytes = b''):
    source = payload()
    data = {'.intenthera/project/' + name: source['project/' + name] for name in GUIDANCE}
    if mode == 'replace':
        data['.intenthera/project/RETAINED_POLICIES.md'] = retained
    data['.intenthera/.gitignore'] = b'/private/\n/state.json\n'
    data['.intenthera/host.json'] = encoded({'version': VERSION, 'delivery': 'plugin', 'source_sha256': source_digest(source), 'hosts': hosts, 'integration': 'pending' if mode == 'adapt' else 'owner-review-required'}) + b'\n'
    return data


def read_retained_policy(path: str):
    source = Path(path)
    if not source.is_absolute():
        raise Conflict('Retained policy needs an absolute source path.')
    tree = Tree(str(source.parent))
    try:
        item = tree.snapshot(source.name)
        if item is None:
            raise Conflict('Retained policy source is missing.')
        item['data'].decode('utf-8')
        return {'path': str(source), **brief(item)}, item['data']
    finally:
        tree.close()


def competing_sources(root: Tree, hosts: list[str]):
    for host in hosts:
        discovery = '.agents' if host == 'codex' else '.claude'
        for name in sorted(SKILLS):
            candidate = f'{discovery}/skills/{name}/SKILL.md'
            if root.snapshot(candidate) is not None:
                raise Conflict('Competing project skill requires reviewed migration: ' + candidate)
        if host == 'claude':
            for role in ('a', 'b'):
                candidate = f'.claude/agents/intenthera-reviewer-{role}.md'
                if root.snapshot(candidate) is not None:
                    raise Conflict('Competing reviewer definition requires reviewed migration: ' + candidate)


def derive(root: Tree, hosts: list[str], mode: str, replacements: list[str], policy_path=None):
    if hosts not in (['codex'], ['claude'], ['codex', 'claude']) or mode not in ('adapt', 'replace'):
        raise Conflict('Invalid host/mode selection.')
    allowed_entries = {ENTRY[h] for h in hosts}
    if len(set(replacements)) != len(replacements) or not set(replacements) <= allowed_entries or (mode == 'adapt' and replacements):
        raise Conflict('Only selected-host AGENTS.md/CLAUDE.md may be explicitly replaced.')
    try:
        s = os.stat('.intenthera', dir_fd=root.fd, follow_symlinks=False)
    except FileNotFoundError:
        s = None
    if s is not None:
        raise Conflict('An existing .intenthera path requires manual review; this version does not update or resume installs.')
    git_private_guard(root)
    competing_sources(root, hosts)
    if (mode == 'replace') != (policy_path is not None):
        raise Conflict('Replace requires --retained-policy; adapt must not select one. An explicitly reviewed empty file means no retained policy.')
    policy, retained = read_retained_policy(policy_path) if policy_path is not None else (None, b'')
    data = fixed_data(hosts, mode, retained)
    for host in hosts:
        entry = ENTRY[host]
        old = root.snapshot(entry)
        if old and mode == 'replace' and entry not in replacements:
            raise Conflict('Explicitly select --replace-entry ' + entry + ' or use adapt.')
        if old and b'<!-- Intenthera ' in old['data']:
            raise Conflict('Existing Intenthera entry pointer requires manual review: ' + entry)
        data[entry] = (old['data'] if old and mode == 'adapt' else b'') + pointer(host, mode)
    records = []
    for path in sorted(data, key=lambda p: (p in allowed_entries, p)):
        old = root.snapshot(path)
        if old and path not in allowed_entries:
            raise Conflict('Existing discovery/file collision: ' + path)
        records.append({'path': path, 'before': brief(old), 'after': {'sha256': digest(data[path]), 'mode': old['mode'] if old else 0o644}})
    plan = {'schema': 2, 'version': VERSION, 'root': str(root.path), 'root_identity': root.identity, 'hosts': hosts, 'mode': mode, 'replace_entries': sorted(replacements), 'retained_policy': policy, 'source_sha256': source_digest(payload()), 'files': records, 'cautions': ['Pause consuming and editing sessions.', 'Integration requires owner review; installation is not semantic adoption.', 'No update/removal/automatic recovery in this development version.']}
    return plan, data


def verify_exclusion(root: Tree):
    result = subprocess.run(['git', '-C', str(root.path), '-c', 'core.fsmonitor=false', 'check-ignore', '--no-index', '-q', '--', '.intenthera/private/__privacy_probe__'], env=git_environment(), capture_output=True)
    if result.returncode != 0 and b'not a git repository' not in result.stderr:
        raise Conflict('Recovery Git exclusion could not be verified. No original bytes were saved.')


def apply_plan(args):
    # Saved JSON does not supply write authority: reconstruct the entire proposal.
    raw = read_plan_file(args.plan)
    supplied = checked_json(raw)
    if not isinstance(supplied, dict) or set(supplied) != {'plan', 'plan_sha256'}:
        raise Conflict('Malformed preview envelope.')
    plan = supplied['plan']
    if not isinstance(plan, dict) or supplied['plan_sha256'] != args.confirm or digest(encoded(plan)) != args.confirm:
        raise Conflict('Confirmation does not match the exact preview.')
    if plan['mode'] == 'replace' and not args.policy_reviewed:
        raise Conflict('Replace needs --policy-reviewed after checking retained mandatory project policies.')
    root = Tree(plan['root'], receiving=True)
    try:
        fresh, data = derive(root, plan['hosts'], plan['mode'], plan['replace_entries'], (plan.get('retained_policy') or {}).get('path'))
        if fresh != plan:
            raise Conflict('Preview is stale: source, root or target files changed. Make a fresh preview.')
        # Exclusive directory creation serializes this one-shot setup. It does not
        # exclude other editors or make this multi-file operation atomic.
        os.mkdir('.intenthera', 0o755, dir_fd=root.fd)
        os.fsync(root.fd)
        root.write('.intenthera/.gitignore', data['.intenthera/.gitignore'], 0o644)
        verify_exclusion(root)
        parent, leaf = root.parent('.intenthera/private')
        try:
            os.mkdir(leaf, 0o700, dir_fd=parent)
            os.fsync(parent)
        finally:
            os.close(parent)
        operation = {'schema': 1, 'operation': uuid.uuid4().hex, 'root_identity': root.identity, 'preview_sha256': args.confirm, 'state': 'incomplete'}
        operation_bytes = encoded(operation) + b'\n'
        root.write('.intenthera/private/operation.json', operation_bytes, 0o600)
        if plan['mode'] == 'replace':
            root.write('.intenthera/private/retained-policy.bin', data['.intenthera/project/RETAINED_POLICIES.md'], 0o600)
        journal = '.intenthera/private/journal.jsonl'
        journal_bytes = b''
        journal_before = None
        def record(event):
            nonlocal journal_bytes, journal_before
            journal_bytes += encoded(event) + b'\n'
            root.write(journal, journal_bytes, 0o600, journal_before)
            journal_before = {'sha256': digest(journal_bytes), 'mode': 0o600}
        record({'event': 'prepared', 'plan': plan})
        for index, item in enumerate(plan['files']):
            path = item['path']
            if path in ENTRY.values():
                for core_item in plan['files']:
                    if core_item['path'] not in ENTRY.values() and brief(root.snapshot(core_item['path'])) != core_item['after']:
                        raise Conflict('Core readback failed before entry activation: ' + core_item['path'])
            before = root.snapshot(path)
            if path == '.intenthera/.gitignore':
                if brief(before) != item['after']:
                    raise Conflict('Recovery exclusion changed.')
                continue
            if brief(before) != item['before']:
                raise Conflict('Preimage changed before backup/write: ' + path)
            backup = None
            if before is not None:
                backup = f'.intenthera/private/original-{index:04d}.bin'
                root.write(backup, before['data'], 0o600)
                if root.snapshot(backup)['sha256'] != before['sha256']:
                    raise Conflict('Original backup failed verification: ' + path)
            record({'event': 'attempt', 'path': path, 'before': item['before'], 'after': item['after'], 'backup': backup})
            root.write(path, data[path], item['after']['mode'], item['before'])
            record({'event': 'written', 'path': path})
            # Entries are last. All installed core/wrappers must be coherent first.
            if path not in ENTRY.values():
                continue
        for item in plan['files']:
            if brief(root.snapshot(item['path'])) != item['after']:
                raise Conflict('Final installed readback differs: ' + item['path'])
        state = {'schema': 1, 'status': 'complete', 'version': VERSION, 'plan_sha256': args.confirm, 'plan': plan}
        record({'event': 'readback-complete'})
        root.write('.intenthera/state.json', encoded(state) + b'\n', 0o600)
        operation['state'] = 'complete'
        root.write('.intenthera/private/operation.json', encoded(operation) + b'\n', 0o600, {'sha256': digest(operation_bytes), 'mode': 0o600})
        print(json.dumps({'files': 'installed and read back', 'integration': 'owner review required', 'runtime': 'not certified by file check', 'project': str(root.path)}, indent=2))
    finally:
        root.close()


def validate_record_paths(plan):
    if not isinstance(plan, dict) or set(plan) != {'schema', 'version', 'root', 'root_identity', 'hosts', 'mode', 'replace_entries', 'retained_policy', 'source_sha256', 'files', 'cautions'} or plan.get('schema') != 2 or plan.get('version') != VERSION:
        raise Conflict('Unknown installation record; preserve it and reconcile manually.')
    hosts = plan.get('hosts')
    if hosts not in (['codex'], ['claude'], ['codex', 'claude']):
        raise Conflict('Invalid installed host record.')
    if plan.get('mode') not in ('adapt', 'replace'):
        raise Conflict('Invalid installed mode.')
    policy = plan.get('retained_policy')
    if plan['mode'] == 'replace':
        if not isinstance(policy, dict) or set(policy) != {'path', 'sha256', 'mode'} or not isinstance(policy['path'], str) or not Path(policy['path']).is_absolute() or not re.fullmatch(r'[0-9a-f]{64}', str(policy['sha256'])) or type(policy['mode']) is not int or not 0 <= policy['mode'] <= 0o777:
            raise Conflict('Malformed retained-policy record.')
    elif policy is not None:
        raise Conflict('Adapt record must not nominate retained policy.')
    allowed = set(fixed_data(hosts, plan['mode'])) | {ENTRY[h] for h in hosts}
    records = plan.get('files')
    if not isinstance(records, list) or len(records) != len(allowed) or {x.get('path') for x in records if isinstance(x, dict)} != allowed:
        raise Conflict('Installation record changes the bounded managed paths. No mutation is permitted.')
    for item in records:
        safe_parts(item['path'])
        if set(item) != {'path', 'before', 'after'} or not isinstance(item['after'], dict) or set(item['after']) != {'sha256', 'mode'} or not re.fullmatch(r'[0-9a-f]{64}', str(item['after']['sha256'])) or type(item['after']['mode']) is not int or not 0 <= item['after']['mode'] <= 0o777:
            raise Conflict('Malformed file record.')
    return records


def check_project(path: str, host: str | None = None):
    root = Tree(path, receiving=True)
    try:
        saved = root.snapshot('.intenthera/state.json')
        if saved is None:
            raise Conflict('No completed installation record. Preserve any originals/journal; setup may be incomplete.')
        if saved['mode'] != 0o600:
            raise Conflict('Private installation record permissions changed.')
        state = checked_json(saved['data'])
        if not isinstance(state, dict) or set(state) != {'schema', 'status', 'version', 'plan_sha256', 'plan'} or state['schema'] != 1 or state['status'] != 'complete' or state['version'] != VERSION or digest(encoded(state['plan'])) != state['plan_sha256']:
            raise Conflict('Malformed/incomplete installation record.')
        plan = state['plan']
        operation = root.snapshot('.intenthera/private/operation.json')
        if operation is None or operation['mode'] != 0o600:
            raise Conflict('Missing operation receipt; reconcile manually.')
        operation_record = checked_json(operation['data'])
        if not isinstance(operation_record, dict) or set(operation_record) != {'schema', 'operation', 'root_identity', 'preview_sha256', 'state'} or operation_record.get('schema') != 1 or not re.fullmatch(r'[0-9a-f]{32}', str(operation_record.get('operation'))) or operation_record.get('state') != 'complete' or operation_record.get('root_identity') != root.identity or operation_record.get('preview_sha256') != state['plan_sha256']:
            raise Conflict('Incomplete or inconsistent operation receipt; reconcile manually.')
        records = validate_record_paths(plan)
        if host is not None and host not in plan['hosts']:
            raise Conflict('This project is not configured for the actual selected host: ' + host)
        competing_sources(root, plan['hosts'])
        if plan['source_sha256'] != source_digest(payload()):
            raise Conflict('Loaded plugin content/version differs from the project binding. Keep the pinned version; commission a reviewed migration before updating.')
        if plan['root'] != str(root.path) or plan['root_identity'] != root.identity:
            raise Conflict('Installed project identity changed.')
        if plan.get('mode') not in ('adapt', 'replace'):
            raise Conflict('Invalid installation mode.')
        retained = b''
        if plan['mode'] == 'replace':
            backup = root.snapshot('.intenthera/private/retained-policy.bin')
            if backup is None or backup['mode'] != 0o600 or backup['sha256'] != plan['retained_policy']['sha256']:
                raise Conflict('Retained-policy backup differs; manual reconciliation required.')
            retained = backup['data']
        expected = fixed_data(plan['hosts'], plan['mode'], retained)
        for index, item in enumerate(records):
            path = item['path']
            expected_mode = 0o644
            if path in ENTRY.values():
                original = b''
                if item['before'] is not None:
                    backup = root.snapshot(f'.intenthera/private/original-{index:04d}.bin')
                    if backup is None or not isinstance(item['before'], dict) or set(item['before']) != {'sha256', 'mode'} or backup['sha256'] != item['before']['sha256'] or backup['mode'] != 0o600:
                        raise Conflict('Original backup/record differs; manual reconciliation required.')
                    original = backup['data'] if plan['mode'] == 'adapt' else b''
                    expected_mode = item['before']['mode']
                host = next(h for h, entry in ENTRY.items() if entry == path)
                expected[path] = original + pointer(host, plan['mode'])
            if item['after']['sha256'] != digest(expected[path]) or item['after']['mode'] != expected_mode:
                raise Conflict('Installed record differs from the independently derived source contract: ' + path)
        problems = [item['path'] for item in records if brief(root.snapshot(item['path'])) != item['after']]
        if problems:
            raise Conflict('Installed files changed or missing: ' + ', '.join(problems))
        git_private_guard(root)
        verify_exclusion(root)
        print(json.dumps({'files': 'coherent', 'integration': 'not assessed by this command', 'runtime': 'not assessed by this command', 'version': VERSION}, indent=2))
    finally:
        root.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    preview = sub.add_parser('preview', help='Read-only exact proposed changes; redirect JSON to a plan file.')
    preview.add_argument('--project', required=True)
    preview.add_argument('--host', choices=('codex', 'claude', 'both'), default='both')
    preview.add_argument('--mode', choices=('adapt', 'replace'), default='adapt')
    preview.add_argument('--replace-entry', action='append', default=[])
    preview.add_argument('--retained-policy', help='Absolute UTF-8 file of owner-selected policies for replace; an explicitly reviewed empty file selects none.')
    apply = sub.add_parser('apply', help='Apply only an unchanged, confirmed preview.')
    apply.add_argument('--plan', required=True)
    apply.add_argument('--confirm', required=True)
    apply.add_argument('--consumers-paused', action='store_true', required=True)
    apply.add_argument('--policy-reviewed', action='store_true')
    check = sub.add_parser('check', help='Read-only file integrity check; not runtime or adoption certification.')
    check.add_argument('--project', required=True)
    check.add_argument('--host', choices=('codex', 'claude'), help='Actual host whose project membership must be verified.')
    args = parser.parse_args()
    if args.command == 'preview':
        root = Tree(args.project, receiving=True)
        try:
            hosts = ['codex', 'claude'] if args.host == 'both' else [args.host]
            plan, _ = derive(root, hosts, args.mode, args.replace_entry, args.retained_policy)
            print(json.dumps({'plan_sha256': digest(encoded(plan)), 'plan': plan}, indent=2))
        finally:
            root.close()
    elif args.command == 'apply':
        apply_plan(args)
    else:
        check_project(args.project, args.host)


if __name__ == '__main__':
    try:
        main()
    except (Conflict, OSError, UnicodeError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print('Setup refused/incomplete: ' + str(exc) + '\nPreserve existing files and any .intenthera/private records. Keep consumers paused after an interrupted apply; consult the pinned release install/migration guide. Do not delete or blindly rerun setup.', file=sys.stderr)
        sys.exit(1)
