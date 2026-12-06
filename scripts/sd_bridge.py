"""Authenticated local Designer client. Never retries a mutation automatically."""
import argparse
import json
import os
from pathlib import Path
import sys
import urllib.request

DEFAULT_SESSION = Path(os.environ.get('USERPROFILE', str(Path.home()))) / 'Documents/Adobe/Adobe Substance 3D Designer/python/sduserplugins/claude_bridge/session.json'

def call(command, params=None, session_path=DEFAULT_SESSION, timeout=90):
    try:
        session = json.loads(Path(session_path).read_text(encoding='utf-8'))
    except FileNotFoundError:
        if command != 'health':
            raise RuntimeError('Designer bridge session is missing; load claude_bridge in Tools > Plugin Manager')
        session = {'host': '127.0.0.1', 'port': 58900}
    if session.get('host') != '127.0.0.1' or (command != 'health' and not session.get('token')):
        raise RuntimeError('Invalid local Designer session')
    base = 'http://127.0.0.1:' + str(int(session['port']))
    endpoint = '/' + command if command in ('health', 'commands') else '/execute'
    body = None if command in ('health', 'commands') else json.dumps({'command': command, 'params': params or {}}).encode('utf-8')
    headers = {'Content-Type': 'application/json'}
    if command != 'health':
        headers['Authorization'] = 'Bearer ' + session['token']
    request = urllib.request.Request(base + endpoint, data=body, headers=headers)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(request, timeout=timeout) as response:
        result = json.load(response)
    if not result.get('ok'):
        raise RuntimeError(result.get('error', str(result)))
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command')
    parser.add_argument('--params', default='{}', help='JSON object; prefer --params-file for shell quoting')
    parser.add_argument('--params-file', type=Path)
    parser.add_argument('--session', type=Path, default=DEFAULT_SESSION)
    parser.add_argument('--timeout', type=float, default=90)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        params = json.loads(args.params_file.read_text(encoding='utf-8-sig') if args.params_file else args.params)
        result = call(args.command, params, args.session, args.timeout)
        text = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text, encoding='utf-8')
        else:
            print(text)
    except Exception as exc:
        print(json.dumps({'ok': False, 'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
