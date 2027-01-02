# Redactions and edits to the Rev6 evidence

The validation ran on 28 December 2026. This file records every difference between the original archive and the files published here.

- Original archive: "Rev6 validation evidence.zip", 70 files, SHA-256 `68a70dd1eb45498d594a82e6911e07cec2f606de64da9cb2b3933d0bdb53b67b`. It is kept unchanged outside this repository.
- 21 files are byte-identical to the original.
- 36 files had workspace paths or the kernel build string replaced. Nothing else in them changed.
- 5 documents had wording edited.
- `SHA256SUMS.txt` was regenerated.
- 7 tool installation and build logs are not published. They hold no design result.

## Replacements

- Clean checkout of the assessed commit: `<CHECKOUT>`
- Validation workspace: `<WORK>`
- Tool downloads and builds: `<TOOLS>`
- Kernel build string: removed, leaving `Linux x86_64`

## Files that differ from the original

| File | Change | Original SHA-256 |
|---|---|---|
| `DEFECT_REGISTER.md` | Wording edited | `c29a0a0b820f46d9298293e707a34cd3c47b9cdb9d3461ac257b628763cd7515` |
| `REV6_ELECTRICAL_VALIDATION_REPORT.md` | Wording edited | `2cae58e8e154865dbf593e92b0c041aeb3a457a7a4bde7623bb6fc87a241df46` |
| `REV6_MECHANICAL_VALIDATION_REPORT.md` | Wording edited | `fd5e243a19332b877a24730e75f7fc5d6e9c4de232cf6b0e4f433b53f3cf289f` |
| `SHA256SUMS.txt` | Regenerated | `8e63cf9ab7a55b974b6a5e07731fd7cea5ec3b02e83afdec31e0e96261716b26` |
| `TOOLCHAIN_VERSIONS.txt` | Wording edited | `bcc68d299ad58b1c71ddb1d25be7de1df190f6ec83bd77377165480f3e388d68` |
| `logs/01_uv_venv.log` | Not published | `98f2ae0ee88bce7b6444deae390bfd1404a266e98669c917eb4a16d3de2f5383` |
| `logs/02_pip_cadquery.log` | Not published | `e62d013c3c3aa65a7a7b5e6032907ac6b2ba4f330769ca311c71fafa728f37a4` |
| `logs/03_cadquery_import.log` | Workspace paths or kernel build replaced | `e320376d0d3379ecd4d10180ebcc8f0b5473bcdb00c751a9d416b9a501c1e291` |
| `logs/04_apt_update.log` | Not published | `a6624ded119569f0da7fbb4e53cb557b113edb5f9807c602ae627973533dda8e` |
| `logs/05_freecad_install.log` | Not published | `417ee512235860c6df2b76d7237ff6f6cde559aeaaf77400f0caafccc2d1a90c` |
| `logs/06_freecad_version.log` | Workspace paths or kernel build replaced | `bbfa5a20bb35b9559e8a24c42de3ccdccae80ed8ca91708b0f72a67fa32ed3c5` |
| `logs/07_kicad_configure.log` | Not published | `23951bfd763fa30c2bf8562ff00d3fa3d0490a34d19bf14023e2e6aca72b479e` |
| `logs/08_kicad_build.log` | Not published | `480901643ec520dd75f430a7513f22aed1f0eef2e6f1d36349c3dad1bf71502c` |
| `logs/08a_kicad_build_part1.log` | Not published | `8e324cde9037fa02170f48fe437aef28ad8be385c80c47fd556e0b461aa1506d` |
| `logs/09_kicad_version.log` | Workspace paths or kernel build replaced | `c3d6b52d3909251f27d19f8e7155b80141d1267c6a6a927d0b9eed5a18a3f587` |
| `logs/10_step_check_DA-01.log` | Workspace paths or kernel build replaced | `70ddeb908c1fd8e1cf6c19d556724c227c21a5de4cb3b1417f64d55558e43a83` |
| `logs/10_step_check_DA-04.log` | Workspace paths or kernel build replaced | `db0b71184d38071f4b3c605fff8321c03717da9dd624e987d9e8cf6e3f3936c5` |
| `logs/10_step_check_QR-02.log` | Workspace paths or kernel build replaced | `18b71ca2c551b61c16f5d339e7484fa3ff96ce1fdb0e4358472f066f8d5d0d36` |
| `logs/10_step_check_QR-04.log` | Workspace paths or kernel build replaced | `2ddc88d34b08f564d5702b573cdb6051f97aa68a2477321ed0aa7cc67496473f` |
| `logs/11_source_vs_step_DA-01.log` | Workspace paths or kernel build replaced | `25ea9b55af5c81e31dab45c2a14f08cf098d95b3611e66b4e5d343c522a731ec` |
| `logs/11_source_vs_step_DA-04.log` | Workspace paths or kernel build replaced | `d842d16d845c841c61ab5b8ceaf834cc1571278ee62e88060bcda9953ec58228` |
| `logs/11_source_vs_step_QR-02.log` | Workspace paths or kernel build replaced | `900aaed987407cfd1b0e879af889cc59a70b4ad0fa0b449b21944ddc035fac5e` |
| `logs/11_source_vs_step_QR-04.log` | Workspace paths or kernel build replaced | `cbb598fa30843950f25c067b3f2d967d1a609eef81bad63b63955c599342bd22` |
| `logs/12_registers_DA-01.log` | Workspace paths or kernel build replaced | `e4773bbfd003f520cc81565723418201ffb7f5a7da42f4579792749622b68592` |
| `logs/12_registers_DA-04.log` | Workspace paths or kernel build replaced | `4b1ebf659c0d0e9e998d62349cf2d6bf50ef70840dfa049e2c569b4ec5736c8f` |
| `logs/12_registers_QR-02.log` | Workspace paths or kernel build replaced | `1737113e929ccac5ea46338ada40f7779684bf22baefb5634259f78a01cb86c0` |
| `logs/12_registers_QR-04.log` | Workspace paths or kernel build replaced | `242623b53b85f1464c8e20d79991a7468d0fcb41642355248aea729bdae3891f` |
| `logs/13_connectivity_DA-01.log` | Workspace paths or kernel build replaced | `b521f0ca78f8022cd6ba5ec3970fd2c295424a92562c8e9a6a5359e0daf519dd` |
| `logs/13_connectivity_DA-04.log` | Workspace paths or kernel build replaced | `25f04c393a8c9235bf18ba3805498da48bd31f5014a25e1280234131664f0677` |
| `logs/13_connectivity_QR-02.log` | Workspace paths or kernel build replaced | `90d903fcd3d87a446b48e95232ce4ebaad00caaecd0f2ce707f0ed689b26fce1` |
| `logs/13_connectivity_QR-04.log` | Workspace paths or kernel build replaced | `c382100cc418207f0b65a73cc1c7e97625779b6c5044cdc9229fbd4eed43a654` |
| `logs/14_freecad_step.log` | Workspace paths or kernel build replaced | `3c2cfe5ab9a500d9e56bcd0957919e19fecebe5e2f23f8b39595139c20d3bdac` |
| `logs/15_mech_numbers.log` | Workspace paths or kernel build replaced | `924c46caf9bd4aa7d8ae6c091b57edc2895c759bb55fa1c34337521ddde7326b` |
| `logs/20_board_geometry.log` | Workspace paths or kernel build replaced | `afb0e1844c832971c389b1d0ae5758ebba7419bb0bbcf01ccfcd6c6d30a99ad2` |
| `logs/21_power_budget.log` | Workspace paths or kernel build replaced | `87cf1ced6cf909b4ac71761a5ae39323c7d7a2f5ffb1b963ffde2b94e6780994` |
| `logs/22_system_maps.log` | Workspace paths or kernel build replaced | `b4b7b1213b61973d9c52dbaeeabbc3a8b9fef5a688614fc49ca8434f6dd1f892` |
| `logs/30_drc_control_demo.log` | Workspace paths or kernel build replaced | `7cde51a8368e27b14f7038db1897823cf0cc30529c1a881a2c7d7f931867cfa0` |
| `logs/31_drc_as_saved.log` | Workspace paths or kernel build replaced | `01888878170c0bd6f54975246b3e4603c6b7348b9ae2558c9b5c53265ac8a26f` |
| `logs/32_drc_as_saved_report.log` | Workspace paths or kernel build replaced | `3daff7ba42a832add1d319b5ed625c97dfe175b0caad52e2b4bcf12439d982a6` |
| `logs/33_drc_zones_refilled.log` | Workspace paths or kernel build replaced | `99212631b779ab445a5fe250d0b11291d116938632ea4ad7d08a85842274a0ea` |
| `logs/34_drc_compare_as_saved.log` | Workspace paths or kernel build replaced | `b06e5f6b8c290f7fed8bc51a598e951356733150316e939097b5a4c746217277` |
| `logs/35_drc_compare_refilled.log` | Workspace paths or kernel build replaced | `f1a41b4da1dc01e600e711d99a73a9f4f73fe41c9a15ef09d0dc94a8cc230a92` |
| `logs/36_plot_B.Cu.log` | Workspace paths or kernel build replaced | `72a7f37dc5e85afb23d6b87ce91048873efef59de2264dc42fea80c31090a422` |
| `logs/36_plot_F.Cu.log` | Workspace paths or kernel build replaced | `9ecc99dbc6354be3e9284ca7b20e616d2cd7c360786b27809009236295a3a492` |
| `logs/36_plot_F.SilkS.log` | Workspace paths or kernel build replaced | `0b6eef8ed6145a08dc104d511ead5cb2e96fef2881bf6a547a634d489493bcb3` |
| `logs/COMMAND_INDEX.txt` | Workspace paths or kernel build replaced | `27cdefd289ebf54c5c4adfb2283bedc999b728467e79ec4f39c6c6094a8903b3` |
| `logs/README.md` | Wording edited | `d60aee12470dd984faa39472d6810a4f70b8c402e7fe90cc2fc2708b3549e19d` |
| `logs/scripts/fc_step.py` | Workspace paths or kernel build replaced | `8663f2454507bd0f25a6899cc5c08b22b8bb790a3fd63002b00cbf099c2fe43e` |
| `logs/scripts/run.sh` | Workspace paths or kernel build replaced | `3027422b1d3e2e2cec60cdf6f4336934e7885bb67670e1ff772786cb29f88475` |
