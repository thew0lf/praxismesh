# Measured evidence (produced by the runner, not by the agent)

- Input commit: `38ee617014b361fc505fc4cae1be141801e32bca`
- Input tree: `f6e8dbc44eb7655250b820c6215cefdec557b7e4`
- Checker: `tools/check-control-crosswalk.mjs`, SHA-256 `fbe5aa54c41d6b9dcc4e28d84c1d9939f2eaa31105552683137c32faf9fd0f72`, last changed in commit `8b78e88ba9ef05e992274c51d5cde4c41cbb2028`
- Runtime: Node v24.24.0, Linux x86_64
- Measured at: 2026-12-25T13:44:44Z
- `node tools/check-control-crosswalk.mjs`: exit 0
- `node tools/check-control-crosswalk.mjs --require-complete`: exit 1 (nonzero is expected while gaps remain)
- Full checker output: `checker-output.json`, SHA-256 `2decf753af4b125140b8cec6b501013cde4e7bcbdd6771ab64a508d5b4c03cb5`
- Counts: `{"errors":0,"frameworkRows":464,"parents":17,"subcontrols":103,"links":1092,"mappedPairs":1009,"parentPairs":1509,"gaps":500,"unlinked":0}`

## Input documents

| File | SHA-256 |
| --- | --- |
| `docs/CONTROL_IMPLEMENTATION_DESIGN.md` | `f9cf6a3559343acfa05a248fecc7a61623aa3851d2de1856f88be1514faeba50` |
| `docs/PCI_DSS_IMPLEMENTATION_MATRIX.md` | `02cad3788353866945b2bd458d0fc5b5f17ddc2ceeeacc73622585e5cd7647f3` |
| `docs/SOC2_IMPLEMENTATION_MATRIX.md` | `6c61be1c131542c8a02a28beee02100a9d9bf16b777ad4c0ac0ecc7deb9caf80` |
| `docs/ISO27001_IMPLEMENTATION_MATRIX.md` | `61ac6caea78537020f6ce01c37369dcb6882ef7726c5146f1a1a3ba73d42ddf7` |

## Negative fixtures

Each fixture copies `docs` and `tools`, applies one change and runs the checker. Every one must be rejected.

| Fixture | Change | Lines changed | Exit | Errors | First error |
| --- | --- | ---: | ---: | ---: | --- |
| NF-1 | Duplicate one PCI matrix row | 1 | 1 | 1 | Duplicate framework row PM-VPCI-1-2-1 |
| NF-2 | Delete one SOC 2 matrix row | 1 | 1 | 4 | SOC2_IMPLEMENTATION_MATRIX expected 61 draft rows, got 60 |
| NF-3 | Point one ISO row at a verification id that does not match its requirement | 2 | 1 | 4 | Requirement/verification identifier mismatch: 4.1 PM-VISO-99-99 |
| NF-4 | Rename one linked verification id in the crosswalk to one that does not exist | 2 | 1 | 1 | Missing or incompatible framework parent PM-C04-04 PM-VPCI-99-9-9 |
| NF-5 | Delete the definition row of one subcontrol | 1 | 1 | 14 | Unknown subcontrol PM-C05-02 |
