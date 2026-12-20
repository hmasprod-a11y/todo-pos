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

- Confirm rights for all contributed code (including any non-owner contributions), historical archives and chunks under `baseline/`, `overrides/`, UI assets, fonts and trademarks. No conclusion about archive contents was made from the file listing alone.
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
- The maintainer reports the application has already been tested and works for evaluation, with continuing development needed. That report does not establish the exact tested binary, comprehensive physical-peripheral acceptance, third-party adoption or production certification.

The release gates above remain open. For the prepared PR's earlier documentation commit, both ToDo tests and Windows build reported success. Its Windows build (run 50677956906) produced downloadable Windows and validation artifacts; recheck CI for any later commit and use those matching the approved release SHA.
