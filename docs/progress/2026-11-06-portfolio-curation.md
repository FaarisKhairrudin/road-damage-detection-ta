# 2026-11-06 — Portfolio curation

## Scope and authorization

The author approved creating a separate local portfolio repository, using the final IEEE manuscript as the narrative reference. The portfolio is a sibling of the private research workspace. No publication, remote setup, commit, data migration, or full retraining was requested. Research source code, notebooks, datasets, checkpoints and LaTeX were read/copied without edits.

## Changes

- Created an independent Git repository on branch `main` with no commits or remotes.
- Built an English README, model notes, dataset setup, provenance and references.
- Retained the two custom architectures and extracted a shared train/evaluate/predict pipeline.
- Preserved effective-number weighting at DetectionModel class level because Trainer rebuilds the model.
- Exported portable policies from actual args.yaml files, plus sanitized archived arguments for both label regimes.
- Bundled final source/target/ablation per-class CSVs and filename manifests; omitted full datasets and weights.
- Regenerated four-class transfer and country figures; retained selected target cases from the manuscript.
- Executed two focused notebooks, adding observations after inspecting their outputs.

## Issues discussed and solutions

1. **Five-class versus four-class transfer.** Legacy zero-shot notebooks aggregate five classes, while the main manuscript compares the same four damage classes. The new pipeline evaluates all model classes and then averages canonical IDs 0–3. Archived per-class CSVs reproduce the manuscript's 0.413 target mAP for YOLOv12n.
2. **Absent target ground-truth class.** `class_result` takes a positional index, not class ID. The refactored metric extractor maps through `ap_class_index`; manhole is marked not evaluated rather than zero AP. A regression test covers the gap before class ID 5.
3. **Wrong similarly named four-class artifact.** An initial curation selected `runs/rdd_4class_local/yolov8n_4cls_test_per_class_metrics.csv`, which has smoke-level mAP 0.2736. The final correct artifact is `runs/rdd_4class_local_pc_lab/yolov8n_4cls_class_weights_test_per_class_metrics.csv`, yielding 0.6311359 and matching the manuscript. The copied file and provenance hash were corrected; research originals were untouched. A manuscript-rounding regression covers every target and four-class ablation row.
4. **Notebook settings versus run settings.** The final six-class runs all record batch 16. Stale per-model notebook defaults and Focal Loss variables are omitted. Effective-number BCE weighting, beta 0.999, is preserved explicitly.
5. **Four-class policy differences.** Actual archived PD/RD four-class runs enable AMP, unlike their six-class runs. RD also records workers=4 and warmup_bias_lr=0.0. Separate four-class configs retain these differences instead of silently calling the policies identical.
6. **Mixed-class country aggregates and older target export.** The portfolio country table follows the manuscript's common-four-class table at three-decimal precision. The 308-image UMAP export is excluded from the evaluated 307-image target story.
7. **Complexity summaries differ.** Legacy parameter/GFLOPs tables differ from manuscript summaries. Numerical efficiency claims are omitted pending canonical checkpoint profiling; accuracy tables are derived from the included CSVs.
8. **Checkpoint module paths changed.** Research custom checkpoints reference `custom_modules`; the new loader registers an import alias before loading them. All five original checkpoints load and run a forward pass in the pinned CPU environment.
9. **Plot legend overlap.** Visual inspection found a legend touching the last bar label. Increased plot headroom, regenerated the figure and reran the notebooks using the corrected figure.

## Validation performed

Environment: isolated temporary Python 3.12.16 virtual environment; torch 2.5.1+cpu, torchvision 0.20.1+cpu, Ultralytics 8.4.108 and pinned portfolio requirements. No environment is committed.

- Six regression tests passed: missing-class positional metrics, target mapping, retained background images and non-destructive preparation, invalid labels, effective-number weights, and manuscript rounding consistency.
- Both custom models built from YAML and passed finite weighted-loss and backward checks with batch=2, 128-pixel synthetic input.
- All five archived six-class best.pt checkpoints loaded with canonical class names and passed forward inference on a random 128-pixel tensor. Checkpoints were read in place, not copied into the portfolio.
- YOLOv8n, YOLOv8-PD and YOLO-RD each completed one CPU training epoch on two synthetic images with random initialization, batch=2 and imgsz=128, including checkpoint save and validation. Smoke metrics are not portfolio results.
- The baseline smoke checkpoint completed the evaluation CLI at imgsz=640 and saved per-class CSV/summary JSON. Prediction CLI saved annotated outputs. Low-quality synthetic smoke checkpoints produced no detections, as expected; this validates execution, not accuracy.
- Both notebooks executed with nbclient without error. Conclusions were added after output inspection.
- CSV-derived tables agree with manuscript rounding; figure generation completed and Python compilation passed.
- All 10 portable training configs passed CLI dry-run. Artifact hashes, local Markdown links and executed notebook schemas passed checks.
- A clean temporary copy containing only Git-visible portfolio files regenerated the summaries and figures without the research workspace. The portfolio contains 76 files, approximately 4.3 MB (excluding Git internals and ignored caches).

Full research training and full real-dataset inference were not repeated. Validation logs and smoke datasets are temporary artifacts outside the repository.
