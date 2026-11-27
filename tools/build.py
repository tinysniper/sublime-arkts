"""Validate package resources and build a dependency-free Sublime package."""
import json
from pathlib import Path
import plistlib
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED


ROOT = Path(__file__).resolve().parents[1]


def main():
    resources = [ROOT / 'ArkTS.sublime-syntax', ROOT / 'ArkTS.sublime-settings']
    version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
    assert re.fullmatch(r'\d+\.\d+\.\d+', version), 'Expected a semantic release version'
    assert '## ' + version in (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
    json.loads((ROOT / 'ArkTS.sublime-settings').read_text(encoding='utf-8'))
    for name in ('Default.sublime-commands', 'Main.sublime-menu'):
        json.loads((ROOT / name).read_text(encoding='utf-8'))
        resources.append(ROOT / name)
    for path in sorted(ROOT.glob('*.tmPreferences')):
        with path.open('rb') as stream:
            plistlib.load(stream)
        resources.append(path)
    triggers = set()
    for path in sorted((ROOT / 'snippets').glob('*.sublime-snippet')):
        snippet = ET.parse(path).getroot()
        trigger = snippet.findtext('tabTrigger')
        assert trigger and trigger not in triggers, path
        assert snippet.findtext('scope') == 'source.arkts - comment - string', path
        assert snippet.findtext('content'), path
        triggers.add(trigger)
        resources.append(path)
    assert len(triggers) == 11
    resources.extend(ROOT / name for name in ('README.md', 'README.zh-CN.md', 'LICENSE', 'VERSION', 'CHANGELOG.md'))
    output = ROOT / 'dist' / 'ArkTS.sublime-package'
    output.parent.mkdir(exist_ok=True)
    with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
        for path in resources:
            archive.write(path, path.relative_to(ROOT).as_posix())
    print('Validated version {}, {} snippets and XML/JSON resources'.format(version, len(triggers)))
    print(output)


if __name__ == '__main__':
    main()
