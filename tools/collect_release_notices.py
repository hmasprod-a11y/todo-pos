"""Stage original license/notice files from the build environment for distribution.

The resulting inventory is evidence, not an SBOM or an assertion of license
compliance. In particular it cannot discover every native DLL license.
"""
import importlib.metadata as metadata
import re
import shutil
import sys
from pathlib import Path, PurePosixPath


def safe_component(value):
    return re.sub(r"[^A-Za-z0-9._-]", "_", value).strip(".") or "unknown"


def notice_path(path):
    parts = PurePosixPath(str(path).replace("\\", "/")).parts
    if not parts or path.is_absolute() or ".." in parts:
        return None
    name = parts[-1].lower()
    if PurePosixPath(name).suffix in (".py", ".pyc", ".pyd", ".so", ".dll", ".exe"):
        return None
    if "licenses" in (part.lower() for part in parts[:-1]) or re.match(
        r"^(license|licence|copying|notice|copyright)([._-].*)?$", name
    ):
        return parts
    return None


def stage_notices(output, distributions=None, python_prefix=None, fallback_root=None):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    packages = metadata.distributions() if distributions is None else distributions
    fallback_root = Path(__file__).resolve().parents[1] / 'third_party' if fallback_root is None else Path(fallback_root)
    inventory = [
        "# Build dependency inventory",
        "",
        f"Python runtime: {sys.version.split()[0]}",
        "Includes packages present in the build environment, not only those frozen into the executable.",
        "Missing notice files and additional native/runtime components require review before public distribution.",
        "",
    ]
    prefix = Path(sys.base_prefix if python_prefix is None else python_prefix)
    runtime_license = next((prefix / name for name in ("LICENSE.txt", "LICENSE") if (prefix / name).is_file()), None)
    if runtime_license:
        shutil.copyfile(runtime_license, output / "PYTHON-LICENSE.txt")
        inventory.append("Python license: PYTHON-LICENSE.txt")
    else:
        inventory.append("Python license: not found in interpreter prefix; check upstream runtime notices.")
    inventory.append("")
    for dist in sorted(packages, key=lambda d: (d.metadata.get("Name") or "").lower()):
        name = dist.metadata.get("Name") or "unknown"
        version = dist.version or "unknown"
        expression = dist.metadata.get("License-Expression") or "; ".join(dist.metadata.get_all("Classifier", []) or [])
        if " :: " in expression:
            expression = "; ".join(x for x in expression.split("; ") if x.startswith("License ::"))
        license_field = dist.metadata.get("License") or ""
        description = " ".join((expression or license_field or "not declared in package metadata").split())
        if len(description) > 400:
            description = description[:397] + "..."
        folder = output / safe_component(name + "-" + version)
        copied = []
        for entry in dist.files or ():
            parts = notice_path(entry)
            if not parts:
                continue
            source = Path(dist.locate_file(entry))
            if not source.is_file():
                continue
            dest = folder.joinpath(*parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
            copied.append(dest.relative_to(output).as_posix())
        # pyserial 3.5 wheels omit the upstream BSD notice. Use the pinned upstream copy only for that version.
        if name.lower() == "pyserial" and version == "3.5":
            upstream = fallback_root / "pyserial-3.5" / "LICENSE.txt"
            if not upstream.is_file():
                raise FileNotFoundError("Missing pinned pyserial 3.5 upstream license")
            folder.mkdir(parents=True, exist_ok=True)
            dest = folder / "UPSTREAM-LICENSE.txt"
            shutil.copyfile(upstream, dest)
            copied.append(dest.relative_to(output).as_posix())
        inventory.append(f"{name}=={version} | {description}")
        if copied:
            inventory.extend("  " + name for name in sorted(set(copied)))
        else:
            inventory.append("  No separate notice file found in installed package; review upstream distribution.")
    (output / "DEPENDENCY_INVENTORY.txt").write_text("\n".join(inventory) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tools/collect_release_notices.py OUTPUT_DIRECTORY")
    stage_notices(sys.argv[1])
