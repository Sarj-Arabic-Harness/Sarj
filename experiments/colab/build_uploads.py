"""Build reproducible Colab uploads from the exact validated package manifests."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import zipfile

PACKAGES = (
    "sarj-openai-api-v2",
    "sarj-staged-full-loop-v1",
    "sarj-staged-allam-full-loop-v1",
)


def build_package(package, destination):
    package, destination = Path(package), Path(destination)
    manifest_path = package / "MANIFEST.json"
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    if not isinstance(manifest, dict) or not manifest:
        raise ValueError("Invalid package manifest")
    sources = {"MANIFEST.json": manifest_bytes}
    for name, digest in manifest.items():
        relative = PurePosixPath(name)
        if (relative.is_absolute() or str(relative) != name or ".." in relative.parts
                or "\\" in name or name == "MANIFEST.json"):
            raise ValueError("Unsafe package path: " + name)
        path = package.joinpath(*relative.parts)
        if (path.is_symlink() or not path.is_file()
                or not path.resolve().is_relative_to(package.resolve())):
            raise ValueError("Missing or unsafe package file: " + name)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Package differs from its validated manifest: " + name)
        sources[name] = data
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Stored entries avoid dependence on the installed compression-library version.
    with zipfile.ZipFile(destination, "x", compression=zipfile.ZIP_STORED) as archive:
        for name, data in sorted(sources.items()):
            info = zipfile.ZipInfo(package.name + "/" + name, (2026, 10, 25, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, data)
    return {
        "file": destination.name,
        "sha256": hashlib.sha256(destination.read_bytes()).hexdigest(),
        "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
        "payload_files": len(manifest),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("/tmp/sarj-colab-uploads"))
    parser.add_argument("--packages-dir", type=Path,
                        default=Path(__file__).resolve().parents[1] / "packages")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    result = {}
    for name in PACKAGES:
        result[name] = build_package(args.packages_dir / name, args.output / (name + ".zip"))
    (args.output / "checksums.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    print("Upload archives:", args.output)


if __name__ == "__main__":
    main()
