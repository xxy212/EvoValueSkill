"""Refresh the standalone case and build standard and SkillHub distribution archives."""
import csv
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'evo-value-skill'
DOCS = ROOT / 'docs'


def refresh_case():
    data = {}
    for key in ['annual', 'peers', 'dividends']:
        with (DOCS / 'case' / (key + '.csv')).open(encoding='utf-8', newline='') as f:
            data[key] = list(csv.DictReader(f))
    if len(data['annual']) != 10 or len(data['peers']) != 10 or len(data['dividends']) != 13:
        raise ValueError('Check the 2015–24 case and the scope of its source tables')
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    path = DOCS / 'index.html'
    html = path.read_text(encoding='utf-8')
    start = '<script id="data-json" type="application/json">'
    if html.count(start) != 1:
        raise ValueError('Case data container missing or ambiguous')
    before, body = html.split(start)
    _, after = body.split('</script>', 1)
    path.write_text(before + start + payload + '</script>' + after, encoding='utf-8', newline='\n')


def bundle():
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    entry = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    version = re.search(r'^  version: "([\d.]+)"$', entry, re.M).group(1)
    extra = f"""slug: evo-value-skill
displayName: EvoValueSkill
version: {version}
summary: 和 AI 一起读年报、追踪每股现金、独立估值、记录分歧并复盘判断。
"""
    for platform in ['agent', 'skillhub']:
        target = dist / ('evo-value-skill-' + platform + '.zip')
        prefix = '' if platform == 'skillhub' else SKILL.name + '/'
        with ZipFile(target, 'w', ZIP_DEFLATED) as out:
            for p in sorted(SKILL.rglob('*')):
                if not p.is_file() or '__pycache__' in p.parts or p.suffix not in {'.py','.md','.svg','.yaml'}:
                    continue
                name = prefix + p.relative_to(SKILL).as_posix()
                if p.name == 'SKILL.md' and platform == 'skillhub':
                    out.writestr(name, entry.replace('---\n', '---\n' + extra, 1))
                else:
                    out.write(p, name)
            out.write(ROOT / 'LICENSE', prefix + 'LICENSE')
        print(target.name)


if __name__ == '__main__':
    refresh_case()
    bundle()
