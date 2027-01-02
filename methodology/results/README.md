Generated outputs land here (`results/<run-id>/`, default `latest`) and are git-ignored.
Each run writes `run_manifest.json`, `cad/*.json` and `structural/<case>/metrics.json`
with per-mesh inputs, logs, `.frd`, `.vtu` (ParaView) and displacement images.
Only small baseline metrics are committed, in `../regression/baseline/`.
