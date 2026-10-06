#!/usr/bin/env python3
"""Intenthera development setup. Preview, explicit application, read-only check.

Project-local previews, explicit upgrades/recovery and read-only portable checks.
No remover, hooks, provider calls or automatic rollback.
Pause consuming/editing sessions: file preimage checks are not a global lock.
"""
from __future__ import annotations

import sys

if __name__ != '__main__' or not sys.flags.isolated:
    sys.exit('Use python3 -I -B with the verified source script; import-based or non-isolated setup is unsupported.')

import argparse
import hashlib
import fcntl
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import uuid

SOURCE = Path(__file__).resolve().parents[1]
VERSION = '0.3.0-dev'
SKILLS = frozenset('setup-project delivery-workflow clarify-requirements clarify-and-record explore-options focused-research deep-technical-research prototype co-plan write-spec plan-tickets map-decisions domain-modeling module-design assess-architecture implement tdd debugging review-changes handoff writing-for-agents assess-code-quality refactor-for-clarity'.split())
GUIDANCE = frozenset(('START_HERE.md', 'CURRENT.md', 'RECORDS.md', 'TRACKER.md'))
EXPLICIT_ONLY = frozenset(('map-decisions', 'clarify-and-record', 'write-spec', 'plan-tickets', 'handoff', 'assess-architecture'))
REQUIRED_RESOURCES = frozenset(('runtime/codex.md', 'runtime/claude.md', 'LICENSES/LICENSE', 'LICENSES/THIRD_PARTY_NOTICES.md', 'LICENSES/Matt-Pocock-MIT.txt', 'LICENSES/Addy-Osmani-MIT.txt', 'skills/delivery-workflow/references/project-planning.md'))
LIMIT = 8 * 1024 * 1024
ENTRY = {'codex': 'AGENTS.md', 'claude': 'CLAUDE.md'}
TRANSITION = '.intenthera-transition'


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

    def assert_current(self) -> None:
        """The anchored descriptor must still name the caller's receiving path."""
        observed = Tree(str(self.path))
        try:
            if observed.identity != self.identity:
                raise Conflict('Project root moved/replaced; preserve the current files and operation.')
        finally:
            observed.close()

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
        self.assert_current()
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
            # Every schema field in these engine-owned records is an integer version.
            if key == 'schema' and type(value) is not int:
                raise Conflict('Schema must be an integer; preserve malformed records for investigation.')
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


def payload(source: Path = SOURCE, version: str = VERSION):
    kit = source
    if not kit.is_dir() or kit.is_symlink():
        raise Conflict('Plugin package missing. Use the complete pinned plugin, not a script alone.')
    tree = Tree(str(source))
    files = {}
    try:
        for base, dirs, names in os.walk(kit, followlinks=False, onerror=refuse_inventory_error):
            directory = Path(base).relative_to(kit).parts
            if directory == ('scripts','__pycache__') and (dirs or len(names)>8):
                raise Conflict('Nested or excessive engine cache housekeeping.')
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
                if parts[:2] == ('scripts','__pycache__'):
                    if len(parts)!=3 or not re.fullmatch(r'project_setup\.cpython-3[0-9]{2}(?:\.opt-[12])?\.pyc',name):
                        raise Conflict('Unexpected engine cache path: '+relative)
                    item=tree.snapshot(relative)
                    if item is None or len(item['data'])>1024*1024 or item['mode']&0o111:
                        raise Conflict('Unsafe or excessive engine cache housekeeping.')
                    # Direct .py execution consumes source. This engine has no plugin-local
                    # imports; caches are neither executed nor unmarshalled by this route.
                    continue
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
        resources = REQUIRED_RESOURCES if version == VERSION or version == '0.2.2-dev' else REQUIRED_RESOURCES - {'skills/delivery-workflow/references/project-planning.md'}
        required = {'plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json', 'scripts/project_setup.py', 'agents/intenthera-reviewer-a.md', 'agents/intenthera-reviewer-b.md'} | {'skills/' + name + '/SKILL.md' for name in SKILLS} | {'project/' + name for name in GUIDANCE} | resources | {'skills/' + name + '/agents/openai.yaml' for name in EXPLICIT_ONLY}
        if not required <= files.keys():
            raise Conflict('Incomplete runtime kit.')
        for name in EXPLICIT_ONLY:
            # These small, versioned native policies have one deliberately exact
            # shape. A permissive YAML interpretation must not bless a changed guard.
            if files['skills/' + name + '/agents/openai.yaml'] != b'policy:\n  allow_implicit_invocation: false\n':
                raise Conflict('Explicit-invocation policy mismatch: ' + name)
        for manifest_path in ('plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json'):
            manifest = checked_json(files[manifest_path])
            if not isinstance(manifest, dict) or manifest.get('name') != 'intenthera' or manifest.get('version') != version:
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


def pointer(host: str, mode: str, version: str = VERSION) -> bytes:
    return (f'\n\n<!-- Intenthera {version} -->\n'
            '# Intenthera project workflow\n\n'
            'Start every new or resumed task at `.intenthera/project/START_HERE.md`.\n'
            f'This session uses the {host} adapter from the actually loaded Intenthera plugin.\n'
            'Use the plugin skills and resources, not similarly named global or project-local copies.\n'
            'Follow existing project safety, authority and data rules. Installation is not approval to change this project.\n'
            + ('Existing workflow integration is pending: inspect conflicts and obtain the owner decision before relying on conflicting routes.\n' if mode == 'adapt' else 'Before acting, read `.intenthera/project/RETAINED_POLICIES.md`; these explicitly retained mandatory project policies remain owner constraints.\n')).encode()


def fixed_data(hosts: list[str], mode: str, retained: bytes = b'', source=None, version: str = VERSION):
    source = payload() if source is None else source
    data = {'.intenthera/project/' + name: source['project/' + name] for name in GUIDANCE}
    if mode == 'replace':
        data['.intenthera/project/RETAINED_POLICIES.md'] = retained
    data['.intenthera/.gitignore'] = b'/private/\n/state.json\n'
    data['.intenthera/host.json'] = encoded({'version': version, 'delivery': 'plugin', 'source_sha256': source_digest(source), 'hosts': hosts, 'integration': 'pending' if mode == 'adapt' else 'owner-review-required'}) + b'\n'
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


def derive(root: Tree, hosts: list[str], mode: str, replacements: list[str], policy_path=None, project_id=None):
    refuse_transition(root)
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
        raise Conflict('An existing .intenthera path is not a first installation; preserve it and use the reviewed migration or recovery route.')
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
    project_id = project_id or uuid.uuid4().hex
    data['.intenthera/project-manifest.json'] = manifest_bytes(project_id, hosts, mode, data)
    records = []
    for path in sorted(data, key=lambda p: (p in allowed_entries, p)):
        old = root.snapshot(path)
        if old and path not in allowed_entries:
            raise Conflict('Existing discovery/file collision: ' + path)
        records.append({'path': path, 'before': brief(old), 'after': {'sha256': digest(data[path]), 'mode': old['mode'] if old else 0o644}})
    plan = {'schema': 3, 'project_id': project_id, 'version': VERSION, 'root': str(root.path), 'root_identity': root.identity, 'hosts': hosts, 'mode': mode, 'replace_entries': sorted(replacements), 'retained_policy': policy, 'source_sha256': source_digest(payload()), 'files': records, 'cautions': ['Pause consuming and editing sessions.', 'Integration requires owner review; installation is not semantic adoption.']}
    return plan, data


def verify_exclusion(root: Tree):
    result = subprocess.run(['git', '-C', str(root.path), '-c', 'core.fsmonitor=false', 'check-ignore', '--no-index', '-q', '--', '.intenthera/private/__privacy_probe__'], env=git_environment(), capture_output=True)
    if result.returncode != 0 and b'not a git repository' not in result.stderr:
        raise Conflict('Recovery Git exclusion could not be verified. No original bytes were saved.')


def private_json(root: Tree, path: str) -> dict | None:
    item = root.snapshot(path)
    if item is None:
        return None
    if item['mode'] != 0o600:
        raise Conflict('Private record permissions changed: ' + path)
    value = checked_json(item['data'])
    if not isinstance(value, dict):
        raise Conflict('Malformed private record: ' + path)
    return value


def local_history(root: Tree) -> str:
    """Completed records may be historical; incomplete/ambiguous ones never pass."""
    state = private_json(root, '.intenthera/state.json')
    operation = private_json(root, '.intenthera/private/operation.json')
    if state is None and operation is None:
        return 'unavailable'
    if state is None or operation is None:
        raise Conflict('Incomplete local history; preserve records and reconcile before continuing.')
    if operation.get('schema') == 1:
        expected = {'schema', 'operation', 'root_identity', 'preview_sha256', 'state'}
        if set(operation) != expected or operation['state'] != 'complete' or set(state)!={'schema','status','version','plan_sha256','plan'} or state.get('schema') != 1 or state.get('status') != 'complete' or operation['preview_sha256'] != state.get('plan_sha256') or not isinstance(state['plan'],dict) or digest(encoded(state['plan']))!=state['plan_sha256']:
            raise Conflict('Incomplete or inconsistent legacy local operation.')
        recorded_root = state['plan'].get('root')
    elif operation.get('schema') == 2:
        if set(operation) != {'schema', 'operation', 'root_identity', 'root', 'preview_sha256', 'state'} or operation['state'] != 'complete' or state != {'schema': 2, 'operation': operation['operation'], 'preview_sha256': operation['preview_sha256'], 'status': 'complete'}:
            raise Conflict('Incomplete or inconsistent active local operation; use reviewed recovery.')
        generation = '.intenthera/private/operations/' + checked_token(operation['operation'])
        receipt = private_json(root, generation + '/receipt.json')
        if receipt != operation:
            raise Conflict('Local operation receipt differs; preserve and reconcile.')
        recorded_root = operation['root']
    else:
        raise Conflict('Unknown local operation schema.')
    checked_token(operation['operation'])
    if not valid_sha(operation['preview_sha256']) or not valid_identity(operation['root_identity']) or not valid_recorded_root(recorded_root):
        raise Conflict('Invalid local operation binding.')
    return 'available' if operation['root_identity'] == root.identity and recorded_root == str(root.path) else 'historical at another location'


def valid_recorded_root(value: object) -> bool:
    # Historical locations need not exist, but malformed bindings never confer authority.
    return isinstance(value, str) and PurePosixPath(value).is_absolute() and '..' not in PurePosixPath(value).parts and not any(ord(c) < 32 or ord(c) == 127 for c in value)


def valid_sha(value: object) -> bool:
    return isinstance(value, str) and re.fullmatch(r'[0-9a-f]{64}', value) is not None


def valid_identity(value: object) -> bool:
    return isinstance(value, list) and len(value) == 2 and all(type(x) is int and x >= 0 for x in value)


def checked_token(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r'[0-9a-f]{32}', value):
        raise Conflict('Malformed operation/project identifier.')
    return value


def bind_local_baseline(root: Tree, plan: dict, data: dict[str, bytes]) -> dict:
    plan['local_before'] = {p: brief(root.snapshot(p)) for p in ('.intenthera/state.json', '.intenthera/private/operation.json')}
    plan['review'] = []
    review_paths = (set(ENTRY.values()) | {'.intenthera/project/RETAINED_POLICIES.md', '.intenthera/host.json'}
                    | {'.intenthera/project/' + name for name in GUIDANCE})
    for path in sorted(set(data) & review_paths):
        before = root.snapshot(path)
        plan['review'].append({'path':path,'before':before['data'].decode('utf-8') if before else None,'after':data[path].decode('utf-8')})
    return plan


def derive_migration(root: Tree, hosts=None, previous_plugin=None, adopt_current=False, project_id=None):
    refuse_transition(root)
    history = local_history(root)
    git_private_guard(root)
    verify_exclusion(root)
    saved = root.snapshot('.intenthera/host.json')
    if saved is None:
        raise Conflict('Missing existing host binding; manual review required.')
    binding = checked_json(saved['data'])
    if not isinstance(binding, dict) or set(binding) != {'version', 'delivery', 'source_sha256', 'hosts', 'integration'} or binding['delivery'] != 'plugin' or not valid_sha(binding['source_sha256']):
        raise Conflict('Malformed or unsupported old host binding.')
    version = binding['version']
    if version not in ('0.2.0-dev', '0.2.1-dev', '0.2.2-dev', VERSION):
        raise Conflict('Unsupported previous plugin version.')
    old_hosts = binding['hosts']
    if old_hosts not in (['codex'], ['claude'], ['codex', 'claude']):
        raise Conflict('Invalid previous host configuration.')
    mode = {'pending': 'adapt', 'owner-review-required': 'replace'}.get(binding['integration'])
    if mode is None:
        raise Conflict('Unknown integration state; preserve the actual owner decision separately.')
    hosts = hosts or old_hosts
    if hosts not in (['codex'], ['claude'], ['codex', 'claude']):
        raise Conflict('Invalid target host selection.')
    competing_sources(root, sorted(set(old_hosts + hosts)))
    retained = b''
    if mode == 'replace':
        policies = root.snapshot('.intenthera/project/RETAINED_POLICIES.md')
        if policies is None:
            raise Conflict('Mandatory retained policies missing; owner review required.')
        retained = policies['data']; retained.decode('utf-8')
    old_source = None
    if previous_plugin:
        old_source = payload(Path(previous_plugin), version)
    elif version == VERSION and binding['source_sha256'] == source_digest(payload()):
        old_source = payload()
    if old_source is None and not adopt_current:
        raise Conflict('Provide --previous-plugin with the pinned old kit, or explicitly preview --adopt-current without historical proof.')
    if old_source is not None and source_digest(old_source) != binding['source_sha256']:
        raise Conflict('Previous plugin does not match the complete old binding.')
    old_manifest = root.snapshot('.intenthera/project-manifest.json')
    project_id = project_id or uuid.uuid4().hex
    if old_manifest is not None:
        value = checked_json(old_manifest['data'])
        if not isinstance(value, dict) or set(value) != {'schema','project_id','version','source_sha256','hosts','mode','custom_entry_sha256','files'} or value['schema'] != 1 or value['version'] != version or value['source_sha256'] != binding['source_sha256'] or value['hosts'] != old_hosts or value['mode'] != mode:
            raise Conflict('Malformed/inconsistent previous portable manifest.')
        project_id = checked_token(value['project_id'])
        # Only project-controlled policy/entry deviations enter this diagnostic preview.
        permitted = {ENTRY[h] for h in old_hosts} | ({'.intenthera/project/RETAINED_POLICIES.md'} if mode == 'replace' else set())
        expected_paths = set(fixed_data(old_hosts, mode, retained)) | {ENTRY[h] for h in old_hosts}
        if not isinstance(value['files'], dict) or set(value['files']) != expected_paths or not isinstance(value['custom_entry_sha256'],dict) or set(value['custom_entry_sha256']) != set(old_hosts) or any(not valid_sha(x) for x in [*value['files'].values(),*value['custom_entry_sha256'].values()]):
            raise Conflict('Malformed previous protected-path contract.')
        for path, sha in value['files'].items():
            current = root.snapshot(path)
            if current is None or (current['sha256'] != sha and path not in permitted):
                raise Conflict('Unrelated protected file drift; reconcile before migration: ' + path)
    if old_source is not None:
        for path, data in fixed_data(old_hosts, mode, retained, old_source, version).items():
            if path == '.intenthera/project/RETAINED_POLICIES.md':
                continue
            current = root.snapshot(path)
            if current is None or current['data'] != data:
                raise Conflict('Old guides/binding differ from the verified previous source: ' + path)
    historical_proof = 'current-baseline adoption; historical proof unavailable'
    if old_source is not None and history!='unavailable':
        state=private_json(root,'.intenthera/state.json')
        if state['schema']==1:
            verify_legacy_history(root,binding,old_source)
            historical_proof='verified legacy source/installation contract; current deviations explicitly reviewed'
        else:
            # Portable history is validated structurally above; migration never fabricates
            # a historic source/backup check when the strict local engine was not exercised.
            historical_proof='previous source matched; current baseline adoption with preserved local records'
    custom = {}
    for selected in old_hosts:
        item = root.snapshot(ENTRY[selected]); suffix = pointer(selected, mode, version)
        if item is None or not item['data'].endswith(suffix) or item['data'].count(b'<!-- Intenthera ') != 1:
            raise Conflict('Ambiguous/changed previous pointer; manual policy review required: ' + ENTRY[selected])
        custom[selected] = item['data'][:-len(suffix)]
    data = fixed_data(hosts, mode, retained)
    for selected in hosts:
        if selected not in custom:
            item = root.snapshot(ENTRY[selected])
            if item and b'<!-- Intenthera ' in item['data']:
                raise Conflict('Unenrolled host has a competing pointer; manual review required.')
            custom[selected] = item['data'] if item else b''
        data[ENTRY[selected]] = custom[selected] + pointer(selected, mode)
    data['.intenthera/project-manifest.json'] = manifest_bytes(project_id, hosts, mode, data)
    for removed in set(old_hosts) - set(hosts):
        data[ENTRY[removed]] = custom[removed]
    records = [{'path':p, 'before':brief(root.snapshot(p)), 'after':{'sha256':digest(b),'mode':(root.snapshot(p) or {'mode':0o644})['mode']}} for p,b in sorted(data.items())]
    plan = {'schema':3,'project_id':project_id,'version':VERSION,'root':str(root.path),'root_identity':root.identity,'hosts':hosts,'mode':mode,'replace_entries':[],'retained_policy':None,'source_sha256':source_digest(payload()),'files':records,
            'cautions':['Pause affected sessions/editors. Review complete current/custom rules and all target changes.','Integration remains separately owner-reviewed. Missing originals cannot be recreated.'],
            'migration':{'old_hosts':old_hosts,'previous_plugin':previous_plugin,'adopt_current':adopt_current,'old_binding_sha256':saved['sha256'],'history':history,'provenance':historical_proof,'unverified_previous_source':old_source is None}}
    if old_source is None:
        plan['cautions'].append('Old guide bodies cannot be verified. Review every current/proposed guide and reconcile all custom or mandatory rules before baseline approval; --baseline-reviewed asserts that reconciliation, not historical proof.')
    return bind_local_baseline(root, plan, data), data


def verify_legacy_history(root: Tree, binding: dict, source: dict[str,bytes]) -> None:
    """Validate preserved schema-1/plan-2 evidence against its own pinned source."""
    state=private_json(root,'.intenthera/state.json');op=private_json(root,'.intenthera/private/operation.json')
    plan=state['plan']
    keys={'schema','version','root','root_identity','hosts','mode','replace_entries','retained_policy','source_sha256','files','cautions'}
    if set(plan)!=keys or plan['schema']!=2 or plan['version']!=binding['version'] or state['version']!=binding['version'] or plan['source_sha256']!=binding['source_sha256'] or plan['hosts']!=binding['hosts'] or plan['root_identity']!=op['root_identity'] or not isinstance(plan['root'],str) or not Path(plan['root']).is_absolute():
        raise Conflict('Legacy installation/source identity differs; preserve for reconciliation.')
    if plan['mode'] not in ('adapt','replace') or plan['mode']!=('adapt' if binding['integration']=='pending' else 'replace'):
        raise Conflict('Legacy mode/mandatory policy conflict.')
    retained=b''
    if plan['mode']=='replace':
        policy=plan['retained_policy'];backup=root.snapshot('.intenthera/private/retained-policy.bin')
        if not isinstance(policy,dict) or set(policy)!={'path','sha256','mode'} or backup is None or backup['mode']!=0o600 or backup['sha256']!=policy['sha256']:
            raise Conflict('Legacy retained-policy original missing/changed.')
        retained=backup['data']
    elif plan['retained_policy'] is not None:
        raise Conflict('Legacy adapt mode nominates unexpected retained policy.')
    expected=fixed_data(plan['hosts'],plan['mode'],retained,source,plan['version'])
    paths=set(expected)|{ENTRY[h] for h in plan['hosts']}
    rows=plan['files']
    if not isinstance(rows,list) or len(rows)!=len(paths) or {x.get('path') for x in rows if isinstance(x,dict)}!=paths:
        raise Conflict('Legacy receipt changes bounded protected paths.')
    for index,row in enumerate(rows):
        if set(row)!={'path','before','after'}:raise Conflict('Malformed legacy row.')
        path=row['path'];safe_parts(path);mode=0o644
        for snapshot in (row['before'],row['after']):
            if snapshot is not None and (not isinstance(snapshot,dict) or set(snapshot)!={'sha256','mode'} or not valid_sha(snapshot['sha256']) or type(snapshot['mode']) is not int or not 0<=snapshot['mode']<=0o777):
                raise Conflict('Malformed legacy snapshot.')
        if path in ENTRY.values():
            original=b''
            if row['before'] is not None:
                backup=root.snapshot(f'.intenthera/private/original-{index:04d}.bin')
                if backup is None or backup['mode']!=0o600 or backup['sha256']!=row['before']['sha256']:
                    raise Conflict('Legacy original missing/changed.')
                original=backup['data'] if plan['mode']=='adapt' else b'';mode=row['before']['mode']
            selected=next(h for h,p in ENTRY.items() if p==path)
            expected[path]=original+pointer(selected,plan['mode'],plan['version'])
        if row['after']!={'sha256':digest(expected[path]),'mode':mode}:
            raise Conflict('Legacy receipt differs from independently derived source contract: '+path)


class Transition:
    """One conforming local mutator; does not lock editors or the entire machine."""
    def __init__(self, root: Tree, operation: str | None = None):
        self.root = root; self.lock = None; self.fd = None
        if operation is None:
            os.mkdir(TRANSITION, 0o700, dir_fd=root.fd)
            os.fsync(root.fd)
        self.fd = os.open(TRANSITION, os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW, dir_fd=root.fd)
        info = os.fstat(self.fd)
        if stat.S_IMODE(info.st_mode) != 0o700 or info.st_uid != os.geteuid():
            self.close(); raise Conflict('Unsafe transition directory owner/mode.')
        self.identity = (info.st_dev, info.st_ino)
        try:
            flags = os.O_RDWR|os.O_NOFOLLOW|os.O_NONBLOCK
            if operation is None: flags |= os.O_CREAT|os.O_EXCL
            self.lock = os.open('lock', flags, 0o600, dir_fd=self.fd)
            info = os.fstat(self.lock)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size != 0 or stat.S_IMODE(info.st_mode) != 0o600 or info.st_uid != os.geteuid():
                raise Conflict('Unsafe transition lock; preserve for manual review.')
            fcntl.flock(self.lock, fcntl.LOCK_EX|fcntl.LOCK_NB)
            self.lock_identity = (info.st_dev, info.st_ino)
            if operation is None:
                operation = uuid.uuid4().hex
                root.write(TRANSITION+'/claim.json',encoded({'schema':1,'operation':operation})+b'\n',0o600)
            self.operation = checked_token(operation)
            self.claim = root.snapshot(TRANSITION+'/claim.json')
            self.assert_owned()
        except BaseException:
            self.close(); raise

    def assert_owned(self) -> None:
        self.root.assert_current()
        actual = os.stat(TRANSITION,dir_fd=self.root.fd,follow_symlinks=False)
        lock = os.stat('lock',dir_fd=self.fd,follow_symlinks=False)
        if (actual.st_dev,actual.st_ino) != self.identity or (lock.st_dev,lock.st_ino) != self.lock_identity or self.root.snapshot(TRANSITION+'/claim.json') != self.claim or checked_json(self.claim['data']) != {'schema':1,'operation':self.operation}:
            raise Conflict('Transition ownership changed; preserve incomplete operation.')

    def write(self, path: str, data: bytes, mode: int, expected=None) -> None:
        """Check ownership around private and managed writes, not just activation."""
        self.assert_owned()
        self.root.write(path, data, mode, expected)
        self.assert_owned()

    def finish(self) -> None:
        self.assert_owned()
        if set(os.listdir(self.fd)) != {'lock','claim.json'}:
            raise Conflict('Unexpected transition contents; preserve for review.')
        os.unlink('claim.json',dir_fd=self.fd);os.fsync(self.fd)
        os.unlink('lock',dir_fd=self.fd);os.fsync(self.fd)
        os.rmdir(TRANSITION,dir_fd=self.root.fd);os.fsync(self.root.fd)

    def close(self) -> None:
        if self.lock is not None: os.close(self.lock); self.lock = None
        if self.fd is not None: os.close(self.fd); self.fd = None


def validate_plan(plan: dict) -> None:
    required = {'schema','project_id','version','root','root_identity','hosts','mode','replace_entries','retained_policy','source_sha256','files','cautions','local_before','review'}
    if not isinstance(plan,dict) or set(plan) not in (required,required|{'migration'}) or plan['schema']!=3 or plan['version']!=VERSION or plan['source_sha256']!=source_digest(payload()) or not valid_identity(plan['root_identity']):
        raise Conflict('Unknown/stale preview schema/source.')
    checked_token(plan['project_id'])
    if plan['hosts'] not in (['codex'],['claude'],['codex','claude']) or plan['mode'] not in ('adapt','replace'):
        raise Conflict('Invalid preview host/mode.')
    allowed = set(fixed_data(plan['hosts'],plan['mode'])) | {'.intenthera/project-manifest.json'} | {ENTRY[h] for h in plan['hosts']}
    if 'migration' in plan:
        old = plan['migration']
        if not isinstance(old,dict) or set(old)!={'old_hosts','previous_plugin','adopt_current','old_binding_sha256','history','provenance','unverified_previous_source'} or old['old_hosts'] not in (['codex'],['claude'],['codex','claude']) or type(old['adopt_current']) is not bool or type(old['unverified_previous_source']) is not bool or not valid_sha(old['old_binding_sha256']):
            raise Conflict('Malformed migration contract.')
        allowed |= {ENTRY[h] for h in old['old_hosts']}
    rows=plan['files']
    if not isinstance(rows,list) or len(rows)!=len(allowed) or {x.get('path') for x in rows if isinstance(x,dict)}!=allowed:
        raise Conflict('Preview changes bounded managed paths.')
    if not isinstance(plan['local_before'],dict) or set(plan['local_before'])!={'.intenthera/state.json','.intenthera/private/operation.json'}:
        raise Conflict('Malformed private baseline.')
    for row in rows:
        if set(row)!={'path','before','after'}: raise Conflict('Malformed file row.')
        safe_parts(row['path'])
    for item in [*(x['before'] for x in rows),*(x['after'] for x in rows),*plan['local_before'].values()]:
        if item is not None and (not isinstance(item,dict) or set(item)!={'sha256','mode'} or not valid_sha(item['sha256']) or type(item['mode']) is not int or not 0<=item['mode']<=0o777):
            raise Conflict('Malformed snapshot contract.')
    if any(x['after'] is None for x in rows):raise Conflict('Missing target snapshot.')


def apply_plan(args) -> None:
    supplied=checked_json(read_plan_file(args.plan))
    if not isinstance(supplied,dict) or set(supplied)!={'plan','plan_sha256'} or supplied['plan_sha256']!=args.confirm or digest(encoded(supplied['plan']))!=args.confirm:
        raise Conflict('Confirmation does not match exact preview.')
    plan=supplied['plan'];validate_plan(plan)
    migrating='migration' in plan
    if migrating != (args.command=='migrate-apply'):
        raise Conflict('Use the apply command matching the preview type.')
    if migrating and plan['migration']['unverified_previous_source'] and not args.baseline_reviewed:
        raise Conflict('Unverified old guides require --baseline-reviewed after owner reconciliation of all current/proposed mandatory rules. Historical proof remains unavailable.')
    if plan['mode']=='replace' and not args.policy_reviewed:
        raise Conflict('Replace needs --policy-reviewed after retaining mandatory rules.')
    root=Tree(plan['root'],receiving=True)
    claim=None
    try:
        refuse_transition(root)
        if migrating:
            old=plan['migration'];fresh,data=derive_migration(root,plan['hosts'],old['previous_plugin'],old['adopt_current'],plan['project_id'])
        else:
            fresh,data=derive(root,plan['hosts'],plan['mode'],plan['replace_entries'],(plan['retained_policy'] or {}).get('path'),plan['project_id']);bind_local_baseline(root,fresh,data)
        if fresh!=plan:
            raise Conflict('Preview is stale: source/root/current files changed; make a fresh preview.')
        claim=Transition(root)
        # Creation of the safe marker precedes every project/private write.
        git_private_guard(root)
        claim.assert_owned()
        if not migrating:
            os.mkdir('.intenthera',0o755,dir_fd=root.fd);os.fsync(root.fd)
            claim.write('.intenthera/.gitignore',data['.intenthera/.gitignore'],0o644)
        verify_exclusion(root)
        claim.assert_owned()
        generation='.intenthera/private/operations/'+claim.operation
        claim.write(generation+'/plan.json',encoded(supplied)+b'\n',0o600)
        for index,row in enumerate(plan['files']):
            before=root.snapshot(row['path'])
            initial_ignore=not migrating and row['path']=='.intenthera/.gitignore'
            if brief(before)!=(row['after'] if initial_ignore else row['before']):
                raise Conflict('Preimage changed before staging: '+row['path'])
            if row['before'] is not None:
                claim.write(generation+f'/original-{index:04d}.bin',before['data'],0o600)
            claim.write(generation+f'/target-{index:04d}.bin',data[row['path']],0o600)
        for name,before in plan['local_before'].items():
            current=root.snapshot(name)
            if brief(current)!=before:raise Conflict('Local history changed before backup.')
            if current:claim.write(generation+'/'+('previous-state.bin' if name.endswith('state.json') else 'previous-operation.bin'),current['data'],0o600)
        execute_transition(root,claim,plan,generation,initial=not migrating)
        print(json.dumps({'files':'installed and read back','integration':'owner review required','runtime':'not certified','version':VERSION},indent=2))
    finally:
        if claim:claim.close()
        root.close()


def validate_journal(data: bytes, plan: dict, operation: str) -> None:
    """Every existing event must belong to this exact known generation/plan."""
    if not data or not data.endswith(b'\n'):
        raise Conflict('Malformed local journal; preserve for reconciliation.')
    paths = {row['path'] for row in plan['files']}
    for line in data.splitlines():
        event = checked_json(line)
        if not isinstance(event, dict):
            raise Conflict('Malformed local journal event.')
        kind = event.get('event')
        if kind in ('prepared', 'recovery-started'):
            expected = {'event': kind, 'operation': operation}
        elif kind in ('readback-complete', 'complete'):
            expected = {'event': kind}
        elif kind == 'written' and event.get('path') in paths:
            expected = {'event': kind, 'path': event['path']}
        elif kind == 'attempt' and type(event.get('index')) is int and 0 <= event['index'] < len(plan['files']):
            row = plan['files'][event['index']]
            expected = {'event': kind, 'path': row['path'], 'before': row['before'], 'after': row['after'], 'index': event['index']}
        else:
            raise Conflict('Unknown local journal event; manual reconciliation required.')
        if event != expected:
            raise Conflict('Journal event differs from the exact generation/plan.')


def execute_transition(root: Tree, claim: Transition, plan: dict, generation: str, initial=False, recovering=False) -> None:
    validate_plan(plan);claim.assert_owned()
    operation={'schema':2,'operation':claim.operation,'root':str(root.path),'root_identity':root.identity,'preview_sha256':digest(encoded(plan)),'state':'incomplete'}
    journal=generation+'/journal.jsonl'
    current=root.snapshot(journal); journal_bytes=current['data'] if current else b''
    if current is not None:
        if current['mode']!=0o600:
            raise Conflict('Malformed local journal; preserve for reconciliation.')
        validate_journal(journal_bytes, plan, claim.operation)
    def event(value):
        nonlocal journal_bytes
        before=brief(root.snapshot(journal));journal_bytes+=encoded(value)+b'\n';claim.write(journal,journal_bytes,0o600,before)
    event({'event':'recovery-started' if recovering else 'prepared','operation':claim.operation})
    index_path='.intenthera/private/operation.json'
    index=root.snapshot(index_path)
    owned_complete=dict(operation,state='complete')
    if brief(index)!=plan['local_before'][index_path] and (not recovering or index is None or checked_json(index['data']) not in (operation,owned_complete)):
        raise Conflict('Intervening local operation change; preserve work.')
    claim.write(index_path,encoded(operation)+b'\n',0o600,brief(index))
    # Entries follow core files; the manifest activates last. Claim remains until receipts complete.
    order=sorted(enumerate(plan['files']),key=lambda x:(x[1]['path']=='.intenthera/project-manifest.json',x[1]['path'] in ENTRY.values(),x[1]['path']))
    for index,row in order:
        claim.assert_owned()
        target=root.snapshot(generation+f'/target-{index:04d}.bin')
        if target is None or target['mode']!=0o600 or target['sha256']!=row['after']['sha256']:
            raise Conflict('Staged target missing/changed; manual reconciliation required.')
        if row['before'] is not None:
            backup=root.snapshot(generation+f'/original-{index:04d}.bin')
            if backup is None or backup['mode']!=0o600 or backup['sha256']!=row['before']['sha256']:
                raise Conflict('Original backup missing/changed; preserve records.')
        current=root.snapshot(row['path'])
        already=brief(current)==row['after']
        if already and (recovering or (initial and row['path']=='.intenthera/.gitignore') or row['before']==row['after']):continue
        if brief(current)!=row['before']:
            raise Conflict('Intervening file change; preserve work: '+row['path'])
        event({'event':'attempt','path':row['path'],'before':row['before'],'after':row['after'],'index':index})
        claim.write(row['path'],target['data'],row['after']['mode'],row['before'])
        event({'event':'written','path':row['path']})
    for row in plan['files']:
        if brief(root.snapshot(row['path']))!=row['after']:raise Conflict('Final readback differs: '+row['path'])
    # Independent source contract reconstruction still applies, not only staged hashes.
    portable_configuration(root,plan['hosts'][0])
    claim.assert_owned();event({'event':'readback-complete'})
    operation['state']='complete'
    receipt=root.snapshot(generation+'/receipt.json')
    if receipt is not None and (not recovering or receipt['mode']!=0o600 or checked_json(receipt['data'])!=operation):
        raise Conflict('Unexpected completed generation receipt; preserve it.')
    claim.write(generation+'/receipt.json',encoded(operation)+b'\n',0o600,brief(receipt))
    claim.write(index_path,encoded(operation)+b'\n',0o600,{'sha256':digest(encoded(dict(operation,state='incomplete'))+b'\n'),'mode':0o600})
    state={'schema':2,'operation':claim.operation,'preview_sha256':operation['preview_sha256'],'status':'complete'}
    current_state=root.snapshot('.intenthera/state.json')
    if brief(current_state)!=plan['local_before']['.intenthera/state.json'] and (not recovering or current_state is None or checked_json(current_state['data'])!=state):
        raise Conflict('Intervening local state change; preserve it.')
    claim.write('.intenthera/state.json',encoded(state)+b'\n',0o600,brief(current_state))
    claim.assert_owned();event({'event':'complete'});claim.finish()


def check_installation(path: str, host: str | None = None) -> None:
    root=Tree(path,receiving=True)
    try:
        refuse_transition(root);portable_configuration(root,host)
        if local_history(root)!='available':raise Conflict('Local recovery history unavailable or belongs to another location.')
        op=private_json(root,'.intenthera/private/operation.json')
        if op['schema']!=2 or op['root']!=str(root.path):raise Conflict('Use the original pinned legacy engine for its historical local receipt.')
        generation='.intenthera/private/operations/'+checked_token(op['operation'])
        envelope=private_json(root,generation+'/plan.json')
        if envelope is None or set(envelope)!={'plan','plan_sha256'} or envelope['plan_sha256']!=op['preview_sha256'] or digest(encoded(envelope['plan']))!=op['preview_sha256']:raise Conflict('Local plan/receipt binding differs.')
        plan=envelope['plan'];validate_plan(plan)
        if plan['root_identity']!=root.identity or plan['root']!=str(root.path):raise Conflict('Local installation identity changed.')
        for index,row in enumerate(plan['files']):
            if brief(root.snapshot(row['path']))!=row['after']:raise Conflict('Installed file differs from exact local plan: '+row['path'])
            target=root.snapshot(generation+f'/target-{index:04d}.bin')
            if target is None or target['mode']!=0o600 or target['sha256']!=row['after']['sha256']:raise Conflict('Staged target/receipt changed.')
            if row['before'] is not None:
                backup=root.snapshot(generation+f'/original-{index:04d}.bin')
                if backup is None or backup['mode']!=0o600 or backup['sha256']!=row['before']['sha256']:raise Conflict('Original backup changed/missing.')
        journal=root.snapshot(generation+'/journal.jsonl')
        if journal is None or journal['mode']!=0o600 or not journal['data'].endswith(b'\n') or checked_json(journal['data'].splitlines()[-1])!={'event':'complete'}:raise Conflict('Local journal incomplete.')
        validate_journal(journal['data'], plan, op['operation'])
        refuse_transition(root)
        root.assert_current()
        print(json.dumps({'files':'coherent','local_recovery':'verified at this location','integration':'not assessed','runtime':'not assessed','version':VERSION},indent=2))
    finally:root.close()


def recovery_preview(root: Tree) -> dict:
    """A read-only reconciliation proposal; it never clears ownership or resumes writes."""
    claim = root.snapshot(TRANSITION+'/claim.json')
    if claim is None or claim['mode'] != 0o600:
        raise Conflict('Incomplete transition claim; manual preservation-first review required.')
    value = checked_json(claim['data'])
    if not isinstance(value,dict) or set(value)!={'schema','operation'} or value['schema']!=1:
        raise Conflict('Malformed claim; manual review required.')
    operation = checked_token(value['operation'])
    generation = '.intenthera/private/operations/'+operation
    envelope = private_json(root,generation+'/plan.json')
    if envelope is None or set(envelope)!={'plan','plan_sha256'} or digest(encoded(envelope['plan']))!=envelope['plan_sha256']:
        raise Conflict('Incomplete original plan; manual reconciliation required.')
    plan = envelope['plan'];validate_plan(plan)
    if plan['root']!=str(root.path) or plan['root_identity']!=root.identity:
        raise Conflict('Interrupted operation moved; preserve history for manual review.')
    git_private_guard(root);verify_exclusion(root)
    files = []
    for index,row in enumerate(plan['files']):
        current=brief(root.snapshot(row['path']))
        if current not in (row['before'],row['after']):
            raise Conflict('Intervening change blocks recovery: '+row['path'])
        target=root.snapshot(generation+f'/target-{index:04d}.bin')
        if target is None or target['mode']!=0o600 or target['sha256']!=row['after']['sha256']:
            raise Conflict('Staging incomplete/changed; manual reconciliation required.')
        if row['before'] is not None:
            backup=root.snapshot(generation+f'/original-{index:04d}.bin')
            if backup is None or backup['mode']!=0o600 or backup['sha256']!=row['before']['sha256']:
                raise Conflict('Required original missing/changed; manual review required.')
        files.append({'path':row['path'],'current':current,'target_sha256':target['sha256']})
    # Recovery also preserves newer local receipts, not only root entry files.
    expected_op={'schema':2,'operation':operation,'root':str(root.path),'root_identity':root.identity,'preview_sha256':envelope['plan_sha256'],'state':'incomplete'}
    expected_state={'schema':2,'operation':operation,'preview_sha256':envelope['plan_sha256'],'status':'complete'}
    for path, permitted in (('.intenthera/private/operation.json',(expected_op,dict(expected_op,state='complete'))),('.intenthera/state.json',(expected_state,))):
        current=root.snapshot(path)
        if brief(current)!=plan['local_before'][path] and (current is None or current['mode']!=0o600 or checked_json(current['data']) not in permitted):
            raise Conflict('Intervening local history change blocks recovery; preserve it.')
    return {'schema':1,'action':'complete-known-transition','root':str(root.path),'root_identity':root.identity,
            'operation':operation,'original_plan_sha256':envelope['plan_sha256'],'source_sha256':source_digest(payload()),
            'claim_sha256':claim['sha256'],'files':files,
            'local_current':{p:brief(root.snapshot(p)) for p in ('.intenthera/state.json','.intenthera/private/operation.json')},
            'cautions':['Confirm previous operator has ended and affected sessions/editors are paused.','Exclusive local lock must be acquired; no PID/age shortcut.','Complete exact known targets only; no automatic rollback.']}


def recover_apply(args) -> None:
    supplied=checked_json(read_plan_file(args.plan))
    if not isinstance(supplied,dict) or set(supplied)!={'plan','plan_sha256'} or supplied['plan_sha256']!=args.confirm or digest(encoded(supplied['plan']))!=args.confirm:
        raise Conflict('Recovery confirmation does not match exact preview.')
    proposal=supplied['plan']
    if not isinstance(proposal,dict) or proposal.get('action')!='complete-known-transition':
        raise Conflict('Unknown recovery action.')
    root=Tree(proposal['root'],receiving=True);claim=None
    try:
        if recovery_preview(root)!=proposal:
            raise Conflict('Recovery preview is stale; preserve changes and preview again.')
        # Exact explicit owner-ended assertion plus a nonblocking lock on the SAME inode.
        # A live conforming predecessor holds that inode, so it cannot be taken over.
        claim=Transition(root,proposal['operation'])
        if recovery_preview(root)!=proposal:
            raise Conflict('Recovery state changed during ownership handover.')
        generation='.intenthera/private/operations/'+claim.operation
        envelope=private_json(root,generation+'/plan.json')
        execute_transition(root,claim,envelope['plan'],generation,recovering=True)
        print(json.dumps({'files':'recovered and read back','integration':'not assessed','runtime':'not assessed','version':VERSION},indent=2))
    finally:
        if claim:claim.close()
        root.close()


def manifest_bytes(project_id: str, hosts: list[str], mode: str, data: dict[str, bytes]) -> bytes:
    """Public configuration identity; contains no installation originals or machine IDs."""
    if not re.fullmatch(r'[0-9a-f]{32}', project_id):
        raise Conflict('Invalid logical project identifier.')
    entries = {}
    for host in hosts:
        content = data[ENTRY[host]]
        suffix = pointer(host, mode)
        if not content.endswith(suffix) or content.count(b'<!-- Intenthera ') != 1:
            raise Conflict('Ambiguous or changed Intenthera pointer: ' + ENTRY[host])
        entries[host] = digest(content[:-len(suffix)])
    return encoded({'schema': 1, 'project_id': project_id, 'version': VERSION,
                    'source_sha256': source_digest(payload()), 'hosts': hosts, 'mode': mode,
                    'custom_entry_sha256': entries,
                    'files': {p: digest(b) for p, b in sorted(data.items())
                              if p != '.intenthera/project-manifest.json'}}) + b'\n'


def portable_configuration(root: Tree, host: str | None) -> dict:
    """Read-only point-in-time integrity, not authentication or semantic adoption."""
    saved = root.snapshot('.intenthera/project-manifest.json')
    if saved is None:
        if root.snapshot('.intenthera/host.json'):
            raise Conflict('Legacy migration required; private history is not portable configuration.')
        raise Conflict('Project is not configured; use setup preview.')
    manifest = checked_json(saved['data'])
    keys = {'schema', 'project_id', 'version', 'source_sha256', 'hosts', 'mode', 'custom_entry_sha256', 'files'}
    if not isinstance(manifest, dict) or set(manifest) != keys or manifest['schema'] != 1:
        raise Conflict('Unknown or malformed portable manifest.')
    if manifest['version'] != VERSION or manifest['source_sha256'] != source_digest(payload()):
        raise Conflict('Loaded plugin content/version differs; use reviewed migration, not a binding refresh.')
    hosts, mode = manifest['hosts'], manifest['mode']
    if hosts not in (['codex'], ['claude'], ['codex', 'claude']) or mode not in ('adapt', 'replace'):
        raise Conflict('Invalid portable host/mode configuration.')
    if host is not None and host not in hosts:
        raise Conflict('This project is not configured for the actual selected host: ' + host)
    competing_sources(root, hosts)
    retained = b''
    if mode == 'replace':
        item = root.snapshot('.intenthera/project/RETAINED_POLICIES.md')
        if item is None:
            raise Conflict('Retained mandatory policies are missing.')
        retained = item['data']
        retained.decode('utf-8')
    expected = fixed_data(hosts, mode, retained)
    custom = manifest['custom_entry_sha256']
    if not isinstance(custom, dict) or set(custom) != set(hosts):
        raise Conflict('Malformed custom-entry contract.')
    observed = {}
    for selected in hosts:
        entry = ENTRY[selected]
        item = root.snapshot(entry)
        suffix = pointer(selected, mode)
        if item is None or not item['data'].endswith(suffix) or item['data'].count(b'<!-- Intenthera ') != 1:
            raise Conflict('Changed or ambiguous entry pointer: ' + entry)
        if digest(item['data'][:-len(suffix)]) != custom[selected]:
            raise Conflict('Project instructions changed; use reviewed configuration-update preview: ' + entry)
        expected[entry] = item['data']
    if manifest_bytes(manifest['project_id'], hosts, mode, expected) != saved['data']:
        raise Conflict('Portable manifest differs from independently derived plugin/project contract.')
    for path, data in expected.items():
        item = root.snapshot(path)
        if item is None or item['data'] != data:
            raise Conflict('Protected file changed or missing: ' + path)
        observed[path] = item['sha256']
    git_private_guard(root)
    verify_exclusion(root)
    for path, sha in observed.items():
        item = root.snapshot(path)
        if item is None or item['sha256'] != sha:
            raise Conflict('Configuration changed during check; retry only after coordination.')
    if root.snapshot('.intenthera/project-manifest.json') != saved:
        raise Conflict('Manifest changed during check.')
    return manifest


def check_project(path: str, host: str | None = None) -> None:
    root = Tree(path, receiving=True)
    try:
        refuse_transition(root)
        operation = root.snapshot('.intenthera/private/operation.json')
        state = root.snapshot('.intenthera/state.json')
        history = local_history(root)
        manifest = portable_configuration(root, host)
        if root.snapshot('.intenthera/private/operation.json') != operation or root.snapshot('.intenthera/state.json') != state:
            raise Conflict('Local operation changed during check.')
        refuse_transition(root)
        root.assert_current()
        print(json.dumps({'files': 'coherent', 'version': VERSION,
                          'integration': 'not assessed by this command', 'runtime': 'not assessed by this command',
                          'local_recovery': history + '; separate check-installation required',
                          'project_id': manifest['project_id']}, indent=2))
    finally:
        root.close()


def refuse_transition(root: Tree) -> None:
    try:
        os.stat(TRANSITION, dir_fd=root.fd, follow_symlinks=False)
    except FileNotFoundError:
        return
    raise Conflict('An unfinished Intenthera transition exists; preserve it and use reviewed recovery.')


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
    local = sub.add_parser('check-installation', help='Strict local recovery/history check; not portable startup.')
    local.add_argument('--project', required=True)
    local.add_argument('--host', choices=('codex', 'claude'))
    migration = sub.add_parser('migrate-preview', help='Reviewed upgrade or same-version rule/host update; read-only.')
    migration.add_argument('--project', required=True)
    migration.add_argument('--host', choices=('codex','claude','both'))
    migration.add_argument('--previous-plugin', help='Absolute pinned old kit path; never executed.')
    migration.add_argument('--adopt-current', action='store_true', help='Explicit new-baseline adoption without historical proof; inspect all rules.')
    migrate_apply = sub.add_parser('migrate-apply', help='Apply an exact confirmed migration preview.')
    migrate_apply.add_argument('--plan', required=True)
    migrate_apply.add_argument('--confirm', required=True)
    migrate_apply.add_argument('--consumers-paused', action='store_true', required=True)
    migrate_apply.add_argument('--policy-reviewed', action='store_true')
    migrate_apply.add_argument('--baseline-reviewed', action='store_true', help='Owner reconciled complete unverified previous guide/policy content; does not prove history.')
    recover = sub.add_parser('recover-preview', help='Read-only exact interrupted-transition reconciliation.')
    recover.add_argument('--project', required=True)
    recovery = sub.add_parser('recover-apply', help='Complete only an exact owner-approved known transition.')
    recovery.add_argument('--plan', required=True)
    recovery.add_argument('--confirm', required=True)
    recovery.add_argument('--consumers-paused', action='store_true', required=True)
    recovery.add_argument('--prior-owner-ended', action='store_true', required=True)
    args = parser.parse_args()
    if args.command == 'preview':
        root = Tree(args.project, receiving=True)
        try:
            hosts = ['codex', 'claude'] if args.host == 'both' else [args.host]
            plan, data = derive(root, hosts, args.mode, args.replace_entry, args.retained_policy)
            bind_local_baseline(root, plan, data)
            print(json.dumps({'plan_sha256': digest(encoded(plan)), 'plan': plan}, indent=2))
        finally:
            root.close()
    elif args.command == 'migrate-preview':
        root=Tree(args.project,receiving=True)
        try:
            hosts = (['codex','claude'] if args.host=='both' else [args.host]) if args.host else None
            plan,data=derive_migration(root,hosts,args.previous_plugin,args.adopt_current)
            print(json.dumps({'plan_sha256':digest(encoded(plan)), 'plan':plan},indent=2))
        finally:root.close()
    elif args.command in ('apply', 'migrate-apply'):
        apply_plan(args)
    elif args.command=='recover-preview':
        root=Tree(args.project,receiving=True)
        try:
            proposal=recovery_preview(root)
            print(json.dumps({'plan_sha256':digest(encoded(proposal)),'plan':proposal},indent=2))
        finally:root.close()
    elif args.command=='recover-apply':
        recover_apply(args)
    elif args.command == 'check-installation':
        check_installation(args.project, args.host)
    else:
        check_project(args.project, args.host)


if __name__ == '__main__':
    try:
        main()
    except (Conflict, OSError, UnicodeError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print('Setup refused/incomplete: ' + str(exc) + '\nPreserve existing files and any .intenthera/private records. Keep consumers paused after an interrupted apply; consult the pinned release install/migration guide. Do not delete or blindly rerun setup.', file=sys.stderr)
        sys.exit(1)
