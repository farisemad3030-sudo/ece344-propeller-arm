"""Extract ECE344_PropellerArm_Project.zip (AES-256 encrypted) cleanly."""

import argparse
import getpass
import os
from pathlib import Path
import pyzipper


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract the encrypted ECE 344 project archive.")
    parser.add_argument("--zip", dest="zip_file", default="ECE344_PropellerArm_Project.zip")
    parser.add_argument("--out", dest="out_dir", default="project_files")
    parser.add_argument("--password", dest="password", default=None)
    args = parser.parse_args()

    pwd = args.password or os.environ.get("ZIP_PASSWORD") or getpass.getpass("Archive password: ")
    zip_path = Path(args.zip_file)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with pyzipper.AESZipFile(zip_path, "r") as zf:
        zf.setpassword(pwd.encode("utf-8"))
        zf.extractall(out_dir)
        count = len(zf.namelist())

    print(f"Extracted {count} files into: {out_dir.resolve()}")
    print(f"Start reading: {(out_dir / 'PROJECT_OVERVIEW.md').resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
