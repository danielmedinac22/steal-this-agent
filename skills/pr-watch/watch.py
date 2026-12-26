#!/usr/bin/env python3
"""Waits until a pull request changes, says what changed, and ends.

Use: python3 watch.py <number> [--every 60] [--hours 2]
"""
import argparse, json, pathlib, subprocess, sys, time

BAD = {'FAILURE', 'ERROR', 'CANCELLED', 'TIMED_OUT', 'ACTION_REQUIRED', 'STARTUP_FAILURE'}
FIELDS = 'state,mergeable,headRefOid,comments,reviews,statusCheckRollup'


def gh(*args):
    run = subprocess.run(['gh', *args], capture_output=True, text=True)
    if run.returncode:
        raise RuntimeError(run.stderr.strip() or 'gh failed')
    return run.stdout


def look(number, me):
    pr = json.loads(gh('pr', 'view', str(number), '--json', FIELDS))
    checks = {}
    for c in pr['statusCheckRollup'] or []:
        result = c.get('conclusion') or c.get('state') or ''
        checks[c.get('name') or c.get('context')] = result if result not in ('PENDING', 'EXPECTED') else ''
    said = {}
    for kind in ('comments', 'reviews'):
        for x in pr[kind]:
            who = (x.get('author') or {}).get('login', 'someone')
            if who != me and (x['body'] or x.get('state') in ('APPROVED', 'CHANGES_REQUESTED')):
                said[x['id']] = f"{who}: {(x['body'] or x['state'])[:200]}"
            elif who != me and kind == 'reviews':
                said[x['id']] = f'{who}: left comments on the code'
    return dict(state=pr['state'], head=pr['headRefOid'], conflict=pr['mergeable'] == 'CONFLICTING', checks=checks, said=said)


def news(old, new):
    if new['state'] != 'OPEN':
        return [new['state'].lower()]
    same = old['head'] == new['head']
    out = [f'check failed: {n}' for n, r in new['checks'].items() if r in BAD and not (same and old['checks'].get(n) == r)]
    out += [f'comment or review from {t}' for i, t in new['said'].items() if i not in old['said']]
    if new['conflict'] and not old['conflict']:
        out.append('conflict with the base branch')
    done = lambda s: bool(s['checks']) and all(s['checks'].values())
    if done(new) and not BAD & set(new['checks'].values()) and not (same and done(old)):
        out.append(f"checks passed: {len(new['checks'])}")
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument('number', type=int)
    a.add_argument('--every', type=float, default=60)
    a.add_argument('--hours', type=float, default=2)
    a = a.parse_args()
    memory = pathlib.Path('.agent/pr-watch') / f'{a.number}.json'
    me = gh('api', 'user', '--jq', '.login').strip()
    # First run: comments and conflicts that are already there do not count as news. Checks do.
    if memory.exists():
        old = json.loads(memory.read_text())
    else:
        old = {**look(a.number, me), 'checks': {}, 'head': ''}
    end, errors = time.time() + a.hours * 3600, 0
    while time.time() < end:
        try:
            new, errors = look(a.number, me), 0
        except RuntimeError as problem:
            errors += 1
            if errors == 5:
                sys.exit(f'GitHub failed five times in a row: {problem}')
            time.sleep(a.every)
            continue
        found = news(old, new)
        memory.parent.mkdir(parents=True, exist_ok=True)
        memory.write_text(json.dumps(new))
        if found:
            print('\n'.join(found))
            return
        old = new
        time.sleep(a.every)
    print('time is up: nothing changed')


if __name__ == '__main__':
    main()
