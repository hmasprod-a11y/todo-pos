# Third-party components and provenance — preliminary review

The original application is proposed for GPL-3.0-only distribution. Third-party works retain their own terms. This inventory is a first-pass review of the declared direct dependencies and build tools, **not** a complete SBOM, legal opinion, or clearance of the executable.

| Component | Published upstream license information | Reference |
| --- | --- | --- |
| Pillow | MIT-CMU | https://pypi.org/project/pillow/ |
| ReportLab | BSD-style | https://pypi.org/project/reportlab/ |
| pywin32 | PSF license metadata | https://pypi.org/project/pywin32/ |
| openpyxl | MIT | https://pypi.org/project/openpyxl/ |
| screeninfo | MIT | https://pypi.org/project/screeninfo/ |
| pyserial | BSD | https://pypi.org/project/pyserial/ |
| cryptography | Apache-2.0 OR BSD-3-Clause | https://pypi.org/project/cryptography/ |
| PyInstaller (build tool) | GPL-2.0 with bundling exception; some files Apache-2.0 | https://pyinstaller.org/en/stable/license.html |
| Inno Setup (installer tool) | upstream terms; review commercial-use policy for intended distribution | https://jrsoftware.org/inno-setup/purchase |

The declared versions are ranges, not a reproducible list of all resolved packages. Upstream metadata does not verify the exact package versions, bundled DLLs, fonts, transitive dependencies, or optional imports in the Windows artifact. The architecture also mentions optional OpenCV; resolve whether it is actually used or distributed.

## Before merging the license or publishing a binary

- Confirm rights for historical archives and chunks under `baseline/`, `overrides/`, UI assets, fonts and trademarks. The maintainer has confirmed ownership of both contributing accounts and their code. No conclusion about archive contents was made from the file listing alone.
- Check repository history and archives for secrets and private or real shop data; do not redistribute such material.
- Record the exact resolved runtime and build versions; inventory the Windows bundle, verify their license texts, include all required notices and complete corresponding-source instructions/material as applicable to the distribution. See https://www.gnu.org/licenses/gpl-3.0.html.
- Review the app's optional licensing policy, Store entitlements and terms so they do not impose additional restrictions on GPL recipients. Commercial distribution and separate support services are possible, but GPL rights must remain intact.
- Confirm the installer tool terms for the intended build and distribute only verified artifacts.
- Keep the license and third-party notices with any approved public distribution.

Status: first-pass source-tree and direct-dependency review only; full provenance, packaged dependency, security and distribution checks remain open.

## Source snapshot review — maintainer field testing and archive integrity

A read-only first-pass review was completed for source commit `fe03fa7754815eda5f58ba4caa14a2ab9ea07af5`:

- All 252 non-baseline tracked text files were retrieved at the same source commit. A limited pattern scan found no obvious private-key blocks, common access-token signatures or long hardcoded secret assignments. This is not a comprehensive secret scan, and Git history, encoded material and the packaged executable were not cleared.
- The historical `baseline/ToDo_POS_1_0_2-source.zip` matches its tracked blob ID but is not readable as a complete ZIP. The separately base64-decoded and concatenated chunks contain a readable central directory listing 42 entries; 26 regular files could be read, and 9 failed ZIP integrity/read checks. No database or product-image payload was listed in that central directory. No obvious token/private-key signatures were detected in the readable archived text. The unreadable entries are NOT cleared. Do not use the historical archives as a release source or alter/delete them without maintainer approval.
- Current code has an optional OpenCV (`cv2`) video import in `todo/app.py`; it is not declared in `requirements.txt`. Confirm whether any approved distribution includes OpenCV and its native dependencies, and if so record their versions and notices.
- The maintainer reports the application is operational and has already been tested; continuing development concerns adding or refining features. That report does not establish the exact tested binary, comprehensive physical-peripheral acceptance, third-party adoption or production certification.

The release gates above remain open. For the prepared PR's earlier documentation commit, both ToDo tests and Windows build reported success. Its Windows build (run 50677956906) produced downloadable Windows and validation artifacts; recheck CI for any later commit and use those matching the approved release SHA.

## Contributor and actual Windows artifact checks

- The main-branch history at `fe03fa7754815eda5f58ba4caa14a2ab9ea07af5` was enumerated (1,004 unique commits): 39 attributed to `hmasprod-a11y`, 965 to `holemed02-sudo`. The owner confirmed that both are their accounts and they hold the rights to the contributed code.
- Windows workflow run 50677956906 reported 318 regression tests passed and all UI, compilation, packaging and installation/upgrade jobs successful. Its portable ZIP passed CRC validation, and both installer and ZIP SHA-256 matched the manifest. The embedded `RELEASE_HEAD.txt` referred to the CI merge commit `72eed51cc35f8b17745273fc626afb6a0a2d1f28`, whose parents were the initial main and PR heads. The artifact's GPL file matched the canonical text after newline normalization. The only DB file listed was the generated synthetic `demo/demo.db`.
- Its install log resolved Python 3.12.10, Pillow 13.0.0, reportlab 5.1.3, pywin32 312, openpyxl 3.1.5, screeninfo 0.9.0, pyserial 3.5, cryptography 51.0.1, cffi 2.1.1, charset-normalizer 3.5.3, et-xmlfile 2.0.0, pycparser 3.12, altgraph 0.17.5, pefile 2024.8.26, pywin32-ctypes 0.2.3, PyInstaller 6.22.3, PyInstaller hooks 2026.11, packaging 26.4, setuptools 84.2.1, and Inno Setup 6.7.1. Those versions describe that run only.
- The artifact also bundles native Python/Tcl/Tk, SQLite, OpenSSL, libffi, zlib and Windows runtime binaries. Cryptography and Tcl/Tk license files were present; other required redistribution notices still needed explicit collection. OpenCV did not appear among the installed dependencies or portable native modules.
- The proposed packaging change stages original installed-package notice files and dependency/version metadata, includes the interpreter license if found, and embeds a Git source snapshot excluding the damaged historical `baseline/` archives. This is evidence for audit, not automatic clearance of bundled native libraries or legal compliance. Before binary publication, inspect the newly generated source and notices, actual native dependencies and any missing license texts; retain exact version and source references and satisfy any corresponding-source obligations.

Windows build 1050 (run 50697861119) passed all automated jobs. Both checksums matched, the portable and source archives passed CRC checks, and the source archive contained the build commit ID `d479d36e6bd25afc377fb3839d29973b856c1aba` while excluding damaged baseline archives. The dependency inventory contained original package notices and Python's license. Pyserial 3.5 had no standalone notice in its installed wheel; a pinned upstream BSD copy is now stored in `third_party/pyserial-3.5/LICENSE.txt` and is staged for that exact version. The next build must be rechecked. No legal or security certification is asserted.
