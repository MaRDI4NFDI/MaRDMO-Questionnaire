'''Check that the series of the questionnaire and of MaRDMO are stated alike (MaRDMO-Plugin#294).

    python ci/check_series.py [MaRDMO checkout]

ci/series.json names the series of this questionnaire and the MaRDMO series it
works with (e.g. 2.5 and 0.8).  Exits with 1 if

- README.md does not say "MaRDMO-Questionnaire 2.5.x works with MaRDMO 0.8.x";
- the given MaRDMO checkout names another questionnaire series in
  [tool.mardmo] of its pyproject.toml (a MaRDMO without [tool.mardmo] is
  older than the series rule and only reported).

Prints the MaRDMO series for the workflow (series=0.8).
'''
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]


def main(plugin=None):
    series = json.loads((ROOT / 'ci' / 'series.json').read_text(encoding='utf-8'))
    questionnaire, mardmo = series['questionnaire'], series['mardmo']
    assert re.fullmatch(r'\d+\.\d+', questionnaire) and re.fullmatch(r'\d+\.\d+', mardmo), series
    errors = []
    sentence = f'MaRDMO-Questionnaire {questionnaire}.x works with MaRDMO {mardmo}.x'
    if sentence not in (ROOT / 'README.md').read_text(encoding='utf-8'):
        errors.append(f'README.md does not say "{sentence}"')
    if plugin:
        match = re.search(r'^\[tool\.mardmo\][^\[]*?^questionnaire\s*=\s*"([\d.]+)"',
                          (Path(plugin) / 'pyproject.toml').read_text(encoding='utf-8'), re.M | re.S)
        if not match:
            print(f'MaRDMO in {plugin} names no questionnaire series ([tool.mardmo]): older than the series rule')
        elif match.group(1) != questionnaire:
            errors.append(f'MaRDMO in {plugin} works with the questionnaire series {match.group(1)}, '
                          f'this questionnaire is {questionnaire} (ci/series.json)')
    for error in errors:
        print(f'::error::{error}')
    print(f'series={mardmo}')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
