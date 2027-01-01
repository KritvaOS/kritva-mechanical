# Models

All models are third-party and are fetched, not committed (`models/model_sources.yaml` holds the source URLs, pinned commits, SHA-256 values, licences and attribution). None is Kritva robot geometry. Run `workflows/fetch_models.sh` to download them into `models/cache/` (git-ignored).

| Model | Repository licence file (CAD coverage unconfirmed) | Role | Modifications |
|---|---|---|---|
| SO-ARM101 upper arm link | Apache-2.0 | Structural and modal FEA | None. Only boundary conditions are applied. |
| ODRI lower leg structure | BSD-3-Clause | Structural FEA | None. |
| ODRI biped 6-DOF assembly (355 solids) | BSD-3-Clause | CAD inspection and STEP round trip only | None. |

The evidence is a repository-level `LICENSE` file read from a clone. That is **not conclusive** for the CAD files: the SO-ARM100 Apache-2.0 file does not separate hardware from software, the ODRI repository has no separate CAD licence, and its copyright years differ between LICENSE and README. CAD licensing is therefore an unresolved question for the upstream authors and the owner. Files are not redistributed here. The ODRI biped assembly is a CAD-only diversity check, not a full workflow validation.
