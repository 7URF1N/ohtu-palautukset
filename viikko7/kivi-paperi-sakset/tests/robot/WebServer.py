"""Robot Framework keywords for starting and stopping the Flask test server."""

import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


class WebServer:
    """Manage the local Flask process for a Robot Framework suite."""

    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url.rstrip("/")
        self.process = None
        self.project_root = Path(__file__).resolve().parents[2]

    def start_web_server(self):
        """Start src/web.py and wait until its home page responds."""
        if self.process is not None and self.process.poll() is None:
            raise RuntimeError("Testipalvelin on jo käynnissä.")

        self.process = subprocess.Popen(
            [sys.executable, str(self.project_root / "src" / "web.py")],
            cwd=self.project_root,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.STDOUT,
        )

        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(
                    "Flask-palvelin pysähtyi ennen kuin se ehti käynnistyä. "
                    "Varmista, ettei portti 8000 ole jo käytössä."
                )
            try:
                with urllib.request.urlopen(self.base_url, timeout=1) as response:
                    if response.status == 200:
                        return
            except (urllib.error.URLError, TimeoutError):
                time.sleep(0.25)

        self.stop_web_server()
        raise RuntimeError("Flask-palvelin ei vastannut 30 sekunnin aikana.")

    def stop_web_server(self):
        """Stop the Flask process started by this library instance."""
        if self.process is None or self.process.poll() is not None:
            return

        self.process.terminate()
        try:
            self.process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=5)
