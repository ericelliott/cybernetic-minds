# HiddenBench reproducibility recovery

The original archives were located in the author's ChatGPT file library. Import their original files without repackaging them as ZIP files in Git. Do not substitute regenerated code for the original analysis.

| Archive | SHA-256 |
| --- | --- |
| hiddenbench-backtest.zip | 5cd43eca4935612856d2ece5a913732d4887c8fc1f03bf58e545f9bafa679cf4 |
| hiddenbench-information-backtest.zip | 9e0ec9cc203470b6ed4e0c75ec2ffead06f38b8fe8d950942d3337a2cdd32591 |
| hiddenbench-results-json.zip | 8d975ec20a67acb2624e26b4127e943e13fee212948155dc59ffad93f2e98c1e |

The benchmark JSON source is https://github.com/Yassellee/HiddenBench_ICML/blob/main/data/benchmark.json (Git blob 918366d953ecfe7e86a0e8cf7906cf757f574012). The public archive is https://huggingface.co/datasets/YuxuanLi1225/HiddenBench-results.

Run locally: python3 scripts/import_hiddenbench.py /path/to/hiddenbench-backtest.zip /path/to/hiddenbench-information-backtest.zip . Review original READMEs, licensing, and outputs before committing extracted files. The raw archive is not imported. No experiment is run by GitHub Actions.

Coverage: run backtest.py with the raw archive path, then within_stratum.py. Remove cached run_features.csv and full_profile_controls.csv first to recompute. Vote information: run extract.py with the raw archive path, then analyze.py and diagnostics.py. Dependencies: numpy, pandas, scikit-learn, statsmodels. Record exact package versions and compare all archived output metrics before claiming independent reproduction.
