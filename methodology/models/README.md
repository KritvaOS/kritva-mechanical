# Models

All models are third-party and are fetched, not committed (`models/model_sources.yaml` holds the source URLs, pinned commits, SHA-256 values, licences and attribution). None is Kritva robot geometry. Run `workflows/fetch_models.sh` to download them into `models/cache/` (git-ignored).

| Model | Source licence | Role | Modifications |
|---|---|---|---|
| SO-ARM101 upper arm link | Apache-2.0 | Structural and modal FEA | None. Only boundary conditions are applied. |
| ODRI lower leg structure | BSD-3-Clause | Structural FEA | None. |
| ODRI biped 6-DOF assembly (355 solids) | BSD-3-Clause | CAD inspection and STEP round trip only | None. |

Licence evidence is a root `LICENSE` file read from a clone, not a web badge. The SO-ARM100 licence does not say whether it covers the CAD files separately, and the ODRI copyright years differ between LICENSE and README. Both points are flagged in the YAML for the owner to confirm.
