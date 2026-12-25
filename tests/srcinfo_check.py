"""For each package folder: `bash -n PKGBUILD`, and .SRCINFO must equal `makepkg --printsrcinfo` (offline, writes nothing)."""
import pathlib
import shutil
import subprocess
import sys

src = pathlib.Path(sys.argv[1])
dirs = sorted(p.parent for p in src.glob("*/PKGBUILD"))
assert dirs, "no PKGBUILD found in " + str(src)
for d in dirs:
    r = subprocess.run(["bash", "-n", str(d / "PKGBUILD")], capture_output=True, text=True)
    print("bash -n", d.name, "->", r.returncode)
    assert r.returncode == 0, r.stderr
    if shutil.which("makepkg") is None:
        print("makepkg not installed: skipping .SRCINFO comparison"); sys.exit(77)
    r = subprocess.run(["makepkg", "--printsrcinfo"], cwd=d, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout == (d / ".SRCINFO").read_text(), d.name + ": .SRCINFO differs from PKGBUILD"
    print(".SRCINFO matches", d.name)
print("srcinfo ok")
