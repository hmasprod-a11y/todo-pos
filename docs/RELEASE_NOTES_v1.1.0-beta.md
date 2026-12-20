# ToDo POS v1.1.0-beta — proposed public preview

**Status: draft; no release/tag or download is promised yet.** The application and Windows binary currently identify as 1.1.0; the proposed GitHub prerelease tag adds a beta designation without changing runtime version identifiers.

## Scope
- Offline-first Windows checkout and inventory workflows.
- Barcode, pack/carton pricing, transactions and stock traceability.
- Retail administration, local backups and Arabic/French/English interface.
- Automated tests, Windows packaging and an isolated synthetic-data demo.

The application is operational and has been tested by its maintainer. Its first public beta is intended to invite contributor feedback while features are added and refined. This does not establish production certification, fiscal certification or broad third-party adoption. Device compatibility, real receipt rendering, and the complete workflow must still be verified in the target shop.

## Release gates (all must be satisfied before publishing)
- [ ] Review first-party rights, archive contents, dependency licenses, notices and corresponding-source obligations in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); confirm approved license scope.
- [ ] Merge reviewed documentation/OSS changes; identify the exact main-branch commit. All three workflows (Quick test build, ToDo tests, Windows build) must pass on that commit per [VALIDATION.md](../VALIDATION.md).
- [ ] Confirm Windows artifact has its `RELEASE_HEAD.txt` matching the approved commit and `SHA256SUMS.txt` matches the extracted ZIP and installer; include licensing notices and corresponding-source material. Confirm the bundled `SOURCE_CODE.zip` matches the build commit and `THIRD_PARTY_LICENSES/DEPENDENCY_INVENTORY.txt` is present; review any missing notices and native-library licensing.
- [ ] Verify clean launch with isolated demo/test data, initial admin PIN change, sale/return, export and backup/restore. Do not use production data during testing.
- [ ] Test scanner, receipt printer, cash drawer, customer display, scale and RFID where applicable; record untested devices. See [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md).
- [ ] Obtain actual UI screenshots using synthetic data if publishing them; remove shop names and identifiers.
- [ ] Once gates pass, create a GitHub prerelease named `ToDo POS v1.1.0-beta` with tag and exact approved commit, source link, Windows ZIP/installer, checksums, tested scope and limitations. Do not mark it as the latest stable release.

Feedback: report reproducible non-sensitive issues on GitHub; use [SECURITY.md](../SECURITY.md) for vulnerabilities.
