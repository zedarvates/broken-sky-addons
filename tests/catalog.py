"""Build the two deterministic, bounded JSON feeds consumed by Broken Sky F1."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES = {
    'p2p-trade': ('uo-p2p-trade', dict(max_distance_m=(2,20), timeout_seconds=(10,300))),
    'compact-tracker': ('quest-tracker', dict(max_quests=(1,5), gap=(0,12))),
    'caldeira-dungeon': ('dungeon-caldeira', dict(service_port=(1024,65535),
        difficulty=['easy','normal','hard','nightmare'], time_limit_minutes=(1,120), staff_pairing=bool)),
    'west-field-respawn': ('uo-creatures-respawn', dict(creature=str, respawn_seconds=(5,3600))),
    'jev-test-players': ('llm-test-players', dict(max_bots=(1,8),timeout_seconds=(1,30),confidence_threshold_pct=(50,99)))
}

def validate_notes(notes):
    if not isinstance(notes, dict) or set(notes) != {'fr', 'en'}:
        raise ValueError('Provide French and English release notes')
    for section in notes.values():
        if not isinstance(section, dict) or set(section) != {'changes', 'benefits'}:
            raise ValueError('Both changes and benefits are required')
        for text in section.values():
            if (not isinstance(text, str) or not text.strip() or len(text) > 100
                    or not text.isprintable() or max(map(len, text.split())) > 32):
                raise ValueError('Use short plain text for release notes')

def add(feed, obj, notes):
    validate_notes(notes)
    name, version = obj['id'], obj['version']
    slot, fields = RULES[name]
    if obj['slot'] != slot or obj['api'] != '>=1.0.0 <2.0.0' or obj.get('requires'):
        raise ValueError(name)
    if not re.fullmatch(r'(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5})){2}', version):
        raise ValueError(version)
    for key, rule in fields.items():
        value = obj['settings'][key]
        if rule is bool:
            valid = type(value) is bool
        elif rule is str:
            valid = isinstance(value,str) and re.fullmatch(r'cr_[a-z0-9_]+',value)
        elif isinstance(rule,list):
            valid = value in rule
        else:
            valid = type(value) is int and rule[0] <= value <= rule[1]
        if not valid:
            raise ValueError((name, key))
    versions = feed.setdefault(name,{})
    text = json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True)
    if version in versions or len(text)>16384 or len(versions)>=64:
        raise ValueError((name,version))
    versions[version] = dict(notes=notes,content=text,sha256=hashlib.sha256(text.encode()).hexdigest())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    notes = json.loads((ROOT/'notes.json').read_text(encoding='utf-8'))
    packages = {}
    demo = {}
    for path in sorted((ROOT/'packages').glob('*.json')):
        obj = json.loads(path.read_text(encoding='utf-8'))
        entry = notes[obj['id']][obj['version']]
        add(packages,obj,entry)
        if obj['version']=='1.0.0':
            add(demo,obj,entry)
            if obj['id']=='p2p-trade':
                obj['version']='1.0.10'
                obj['settings'].update(max_distance_m=8,timeout_seconds=90)
                add(demo,obj,{
                    'fr': dict(changes='Portée par défaut de 6 à 8 m et délai de 60 à 90 s.',
                               benefits='Plus de temps pour échanger. Votre portée personnalisée reste active.'),
                    'en': dict(changes='Default range rises from 6 to 8 m and timeout from 60 to 90 s.',
                               benefits='More time to trade. Your custom range stays in effect.')})
            elif obj['id']=='caldeira-dungeon':
                obj['version']='1.1.0'
                add(demo,obj,{
                    'fr': dict(changes='Version de démonstration. Les règles du donjon restent identiques.',
                               benefits='Testez la mise à jour et la restauration sans modifier la difficulté.'),
                    'en': dict(changes='Demo version. Dungeon rules stay the same.',
                               benefits='Try updating and restoring without changing difficulty.')})
    for path,feed in [('catalog.json',packages),('tests/demo.json',demo)]:
        if set(feed)!=set(RULES) or any('1.0.0' not in rows for rows in feed.values()):
            raise ValueError('Missing base package')
        payload=(json.dumps(dict(schema=1,packages=feed),indent=2,sort_keys=True)+'\n').encode()
        if len(payload)>262144:
            raise ValueError('Feed too large')
        if args.check:
            if (ROOT/path).read_bytes()!=payload:
                raise ValueError('Regenerate '+path)
        else:
            (ROOT/path).write_bytes(payload)
        print(path,len(feed),'packages',sum(map(len,feed.values())),'versions')
if __name__=='__main__':
    main()
