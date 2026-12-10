# MaRDMO-Questionnaire

<p align="center">
  <a href="https://github.com/MaRDI4NFDI/MaRDMO-Questionnaire/actions/workflows/checks.yml?query=branch%3Amain"><img alt="checks" src="https://img.shields.io/github/actions/workflow/status/MaRDI4NFDI/MaRDMO-Questionnaire/checks.yml?branch=main&label=checks"></a>
  <a href="https://github.com/MaRDI4NFDI/MaRDMO-Questionnaire/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/MaRDI4NFDI/MaRDMO-Questionnaire"></a>
  <a href="https://github.com/MaRDI4NFDI/MaRDMO-Plugin"><img alt="MaRDMO plugin" src="https://img.shields.io/pypi/v/MaRDMO?label=MaRDMO%20plugin"></a>
  <a href="https://github.com/MaRDI4NFDI/MaRDMO-Questionnaire/blob/main/LICENSE.md"><img alt="License" src="https://img.shields.io/github/license/MaRDI4NFDI/MaRDMO-Questionnaire"></a>
  <a href="https://fair-software.eu"><img alt="fair-software.eu" src="https://img.shields.io/badge/fair--software.eu-%E2%97%8F%20%20%E2%97%8F%20%20%E2%97%8F%20%20%E2%97%8F%20%20%E2%97%8B-yellow"></a>
</p>

This repository contains the questionnaire for the [MaRDMO-Plugin](https://github.com/MaRDI4NFDI/MaRDMO-Plugin) developed by the [Mathematical Research Data Initiative](https://www.mardi4nfdi.de/about/mission) (MaRDI). 

## Structure of the MaRDMO-Questionnaire directory

```bash
. 
├── catalog - Questionnaire Files 
│   ├── conditions.xml - individual conditions of Questionnaire 
│   ├── attributes.xml - individual domains of Questionnaire 
│   ├── optionsets.xml - individual options of Questionnaire
│   ├── mardmo-model-catalog.xml - Model Questionnaire
│   ├── mardmo-algorithm-catalog.xml - Algorithm Questionnaire
│   ├── mardmo-interdisciplinary-workflow-catalog.xml - Interdisciplinary Workflow Questionnaire 
│   └── mardmo-search-catalog.xml - Search Questionnaire
│ 
├── ci
│   └── check_catalog.py - Checks of the catalog files
│ 
├── CITATION.cff - Citation metadata (GitHub, Zenodo)
└── LICENSE.md 
```

## Usage of MaRDMO-Questionaire

Check out the [MaRDMO-Plugin](https://github.com/MaRDI4NFDI/MaRDMO-Plugin) for further information.  

MaRDMO-Questionnaire 2.5.x works with MaRDMO 0.8.x: every release of the one with every release of the other (the series are named in `ci/series.json`; see the plugin's release documentation for the rule).

## Checks

Every push and pull request runs two checks, a merge into `main` a third (`.github/workflows/checks.yml`):

- **Catalog files** (`ci/check_catalog.py`): all files are well-formed XML; every referenced element (attribute, option set, option, question, question set, page, section, catalog, condition) is defined; no element is defined twice in a file or differently in two files (RDMO imports one element per URI, the file imported last would win); every widget type is known to the latest RDMO release; every text is given in English and German.
- **MaRDMO tests**: the tests of the [MaRDMO-Plugin](https://github.com/MaRDI4NFDI/MaRDMO-Plugin) with this questionnaire, which also import it into RDMO. The plugin branch is the one with the same name as this branch, else the one of the integration branch (e.g. `0.8.0`) this branch is based on, else `main`; instead of `main`, the plugin's integration branch of the MaRDMO series in `ci/series.json` while the plugin's `main` is still of another series. The series of the plugin must be this questionnaire's (`ci/check_series.py`).
- **MaRDMO releases** (after a merge into `main`): the tests of every MaRDMO release of the series in `ci/series.json` with this questionnaire.

To check the catalog files locally (needs RDMO, `pip install rdmo`):

```bash
python ci/check_catalog.py catalog
```

## Citation

Please cite the MaRDMO-Questionnaire with its Zenodo DOI [10.5281/zenodo.13760749](https://doi.org/10.5281/zenodo.13760749), which always points to the latest release; the citation metadata are in [`CITATION.cff`](CITATION.cff) (GitHub: "Cite this repository").
