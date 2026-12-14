#!/usr/bin/env python3
"""扫描 notes/ 下所有日期笔记，重建 README 里的索引表格。"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / 'notes'

START = '<!-- index:start -->'
END = '<!-- index:end -->'


def first_line(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('# '):
            return line[2:].strip()
    return path.stem


def main():
    rows = []
    for path in sorted(NOTES.glob('*.md'), reverse=True):
        title = first_line(path)
        # 标题形如「2026-12-14 · 第 1 天」，取日期和主题
        parts = [p.strip() for p in title.split('·')]
        date = parts[0] if parts else path.stem
        topic = ' · '.join(parts[1:]) if len(parts) > 1 else ''
        rows.append('| %s | %s | [%s](./notes/%s) |' % (date, topic, path.stem, path.name))

    table = ['| 日期 | 主题 | 笔记 |', '| --- | --- | --- |'] + rows if rows else ['_还没有笔记_']
    block = START + '\n' + '\n'.join(table) + '\n' + END

    readme = ROOT / 'README.md'
    text = readme.read_text(encoding='utf-8')
    if START in text and END in text:
        text = re.sub(re.escape(START) + r'.*?' + re.escape(END), block, text, flags=re.S)
    else:
        text = text.rstrip() + '\n\n' + block + '\n'
    readme.write_text(text, encoding='utf-8')
    print('索引已更新，共 %d 篇' % len(rows))


if __name__ == '__main__':
    main()