#!/usr/bin/env python3
"""Print gate for the day-one tear sheet and the universal emergency card.

Prints print-clean when those two pages lack "do not use", "Demoted", and
"<!-- src:", and sole-source-cards.md does not state a newborn breaths-per-minute
number. A line that keeps that rate off the card is not a stated number.
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGES = (
    '05-tools-templates/day-one-tear-sheet.md',
    '05-tools-templates/universal-emergency-card.md',
)
SOLE = '05-tools-templates/sole-source-cards.md'
BANNED = ('do not use', 'Demoted', '<!-- src:')
RATE = re.compile(
    r'\b\d{1,3}\s*(?:to|–|-|—)\s*\d{1,3}\s*(?:breaths|squeezes)\b'
    r'|\b\d{1,3}\s*(?:breaths|squeezes)\s*(?:per|/)\s*min'
    r'|\b\d{1,3}\s*(?:to|–|-|—)\s*\d{1,3}\s*(?:per|/)\s*min',
    re.I,
)
HOLD = ('stays off', 'not on this card', 'do not print', 'unwritten')

def newborn_rate(text):
    in_c21 = False
    for line in text.splitlines():
        if line.startswith('## C21'):
            in_c21 = True
            continue
        if in_c21 and (line.startswith('## ') or line.startswith('# ')):
            in_c21 = False
        low = line.lower()
        if any(h in low for h in HOLD):
            continue
        if RATE.search(line) and (in_c21 or 'newborn' in low or 'just born' in low):
            return True
        if 'newborn' in low and 'breath' in low and re.search(r'\b\d{2,3}\b', line):
            return True
    return False

def main():
    bad = []
    for rel in PAGES:
        text = open(os.path.join(ROOT, rel), encoding='utf-8').read()
        for token in BANNED:
            if token in text:
                bad.append('%s contains %r' % (rel, token))
    sole = open(os.path.join(ROOT, SOLE), encoding='utf-8').read()
    if newborn_rate(sole):
        bad.append('%s contains a newborn breaths-per-minute number' % SOLE)
    if bad:
        print('\n'.join(bad))
        return 1
    print('print-clean')
    return 0

if __name__ == '__main__':
    sys.exit(main())
