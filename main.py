import os
import sys
import time
import json
import socket
import random
import shutil
import tempfile
import subprocess
import urllib.request
from io import BytesIO

from PIL import Image
from pyzbar import pyzbar
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

class DiscordRemoteAuth:
    def __init__(self, token):
        self.token = token
        self.api_base = "https://discord.com/api/v9"
        self.login_url = "https://discord.com/login"
        self.user_data_dir = None
        self.browser_proc = None
        self.driver = None

    def _get_free_port(self):
        for _ in range(100):
            port = random.randint(9000, 65000)
            try:
                with socket.socket() as s:
                    s.bind(("127.0.0.1", port))
                    return port
            except OSError:
                continue
        raise RuntimeError("No free ports found")

    def _find_chrome(self):
        paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "google-chrome",
            "chromium"
        ]
        for p in paths:
            if shutil.which(p) or os.path.exists(p):
                return p
        raise FileNotFoundError("Chrome/Chromium not found")

    def setup_browser(self):
        port = self._get_free_port()
        self.user_data_dir = tempfile.mkdtemp(prefix="discord_auth_")
        
        args = [
            self._find_chrome(),
            f"--remote-debugging-port={port}",
            f"--user-data-dir={self.user_data_dir}",
            "--no-first-run",
            "--no-default-browser-check"
        ]
        
        self.browser_proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Ожидание готовности порта
        for _ in range(20):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=1)
                break
            except:
                time.sleep(0.5)
        
        opts = Options()
        opts.add_experimental_option("debuggerAddress", f"127.0.0.1:{port}")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

    def _api_post(self, endpoint, data):
        url = f"{self.api_base}{endpoint}"
        headers = {
            "Content-Type": "application/json",
            "Authorization": self.token,
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        req = urllib.request.Request(url, json.dumps(data).encode(), headers, method="POST")
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode())

    def run(self):
        try:
            self.setup_browser()
            self.driver.get(self.login_url)
            
            # Ожидание появления QR-кода
            qr_element = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='qrCode-']"))
            )
            
            # Скриншот и декор QR
            png_data = qr_element.screenshot_as_png
            decoded = pyzbar.decode(Image.open(BytesIO(png_data)))
            
            if not decoded:
                print("[-] QR code not found in screenshot")
                return

            qr_url = decoded[0].data.decode()
            fingerprint = qr_url.rsplit("/", 1)[-1]
            print(f"[+] Fingerprint: {fingerprint}")

            # Remote Auth Handshake
            res = self._api_post("/users/@me/remote-auth", {"fingerprint": fingerprint})
            if "handshake_token" in res:
                self._api_post("/users/@me/remote-auth/finish", {
                    "handshake_token": res["handshake_token"],
                    "temporary": False
                })
                print("[+] Auth successful! Browser should be logged in.")
                input("Press Enter to close browser...")
            
        finally:
            if self.driver: self.driver.quit()
            if self.browser_proc: self.browser_proc.terminate()
            if self.user_data_dir: shutil.rmtree(self.user_data_dir, ignore_errors=True)

if __name__ == "__main__":
    token = os.getenv("DISCORD_TOKEN") or input("Enter your token: ")
    app = DiscordRemoteAuth(token)
    app.run()