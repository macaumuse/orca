"""Read-only inventory by default. Optional verified desktop download."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener

REPO = "stablyai/orca"
API = "https://api.github.com/repos/" + REPO + "/releases/latest"
FILES = {
    "Windows": ("orca-windows-setup.exe", "orca-windows-setup-arm64.exe"),
    "Darwin": ("orca-macos-x64.dmg", "orca-macos-arm64.dmg"),
    "Linux": ("orca-linux.AppImage", "orca-linux-arm64.AppImage"),
}


def asset(system, machine):
    arch = machine.lower()
    if system not in FILES or arch not in ("amd64", "x86_64", "arm64", "aarch64"):
        raise ValueError("Unsupported platform")
    return FILES[system][int(arch in ("arm64", "aarch64"))]


class GithubOnly(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        dest = urlsplit(newurl)
        if dest.scheme != "https" or dest.netloc not in (
            "github.com", "release-assets.githubusercontent.com",
            "objects.githubusercontent.com", "api.github.com"
        ):
            raise ValueError("Unexpected redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def resolve(release, name):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch(r"v\d+\.\d+\.\d+", tag):
        raise ValueError("Expected stable release")
    item, = [a for a in release["assets"] if a["name"] == name]
    url = f"https://github.com/{REPO}/releases/download/{tag}/{name}"
    if item["browser_download_url"] != url or not re.fullmatch(
        "sha256:[0-9a-f]{64}", item["digest"] or ""
    ):
        raise ValueError("Bad asset")
    return url, item["digest"][7:]


def download(stream, name, digest):
    folder = Path(tempfile.mkdtemp(prefix="orca-", dir="."))
    path = folder / name
    h = hashlib.sha256()
    try:
        with path.open("xb") as out:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                h.update(block)
                out.write(block)
        if h.hexdigest() != digest:
            raise ValueError("Digest mismatch")
    except Exception:
        path.unlink(missing_ok=True)
        folder.rmdir()
        raise
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    for flag in ("plan", "download", "open"):
        flags.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    system = platform.system()
    machine = platform.machine()
    if system == "Windows":
        machine = os.getenv("PROCESSOR_ARCHITEW6432") or machine
    if system == "Darwin" and subprocess.run(
        ["/usr/sbin/sysctl", "-n", "hw.optional.arm64"],
        capture_output=True
    ).stdout.strip() == b"1":
        machine = "arm64"
    print(system, machine)
    cli = "orca-ide" if system == "Linux" else "orca"
    for cmd in (cli, "git", "codex", "claude"):
        print(cmd, "on PATH" if shutil.which(cmd) else "not on PATH")
    if system == "Linux" and "microsoft" in platform.release().lower():
        raise ValueError("Use Windows host")
    name = asset(system, machine)
    print("Desktop:", name)
    if not any(vars(args).values()):
        return
    opener = build_opener(GithubOnly())
    with opener.open(API, timeout=30) as response:
        url, digest = resolve(json.load(response), name)
    print(url, "SHA256", digest)
    if args.plan:
        return
    with opener.open(url, timeout=120) as stream:
        path = download(stream, name, digest)
    print("Verified:", path.relative_to(Path.cwd()) if path.is_absolute() else path)
    if not args.open:
        return
    if system == "Windows":
        os.startfile(str(path.resolve()))
    elif system == "Darwin":
        subprocess.run(["/usr/bin/open", str(path.resolve())], check=True)
    else:
        path.chmod(0o700)
        subprocess.Popen([str(path.resolve())])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, TypeError, subprocess.SubprocessError) as exc:
        raise SystemExit("Stopped (" + type(exc).__name__ +
                         "). Check platform, network and official release metadata.") from None
