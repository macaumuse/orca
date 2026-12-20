import hashlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import orca_setup as s


class SetupTests(unittest.TestCase):
    def test_assets(self):
        for os_name, x64, arm in [
            ("Darwin", "orca-macos-x64.dmg", "orca-macos-arm64.dmg"),
            ("Windows", "orca-windows-setup.exe", "orca-windows-setup-arm64.exe"),
            ("Linux", "orca-linux.AppImage", "orca-linux-arm64.AppImage"),
        ]:
            self.assertEqual(s.asset(os_name, "AMD64"), x64)
            self.assertEqual(s.asset(os_name, "aarch64"), arm)
        with self.assertRaises(ValueError):
            s.asset("Windows", "i386")

    def test_release(self):
        name = "orca-linux.AppImage"
        url = "https://github.com/stablyai/orca/releases/download/v1.2.3/" + name
        item = dict(name=name, browser_download_url=url, digest="sha256:" + "f"*64)
        release = dict(tag_name="v1.2.3", draft=False, prerelease=False, assets=[item])
        self.assertEqual(s.resolve(release, name), (url, "f"*64))
        for altered in [dict(release, prerelease=True), dict(release, assets=[]),
                        dict(release, assets=[dict(item, digest=None)]),
                        dict(release, assets=[dict(item, browser_download_url=url+"x")])]:
            with self.assertRaises(ValueError):
                s.resolve(altered, name)

    def test_redirect(self):
        for url in ["http://github.com/", "https://github.com.example.org/"]:
            with self.assertRaises(ValueError):
                s.GithubOnly().redirect_request(None, None, 302, "", {}, url)

    def test_download(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root) / "new"
            folder.mkdir()
            with patch.object(s.tempfile, "mkdtemp", return_value=str(folder)):
                with self.assertRaises(ValueError):
                    s.download(io.BytesIO(b"x"), "test", "0"*64)
                self.assertFalse(folder.exists())
                folder.mkdir()
                path = s.download(io.BytesIO(b"x"), "test", hashlib.sha256(b"x").hexdigest())
                self.assertEqual(path.read_bytes(), b"x")
