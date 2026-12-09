#!/usr/bin/env python3
"""Rebuild the The Lounge TOS packages deterministically into dist/."""
import gzip
import hashlib
import io
import json
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEY = "thelounge"
APP_ID = "thelounge-fe2131art"
VERSION = "4.5.2"
HOST_PORT = 18185
PUBLISHER = "fe2131-art"
HELP_URL = "https://github.com/thelounge/thelounge"
OFFICIAL_URL = "https://thelounge.chat"
PLATFORMS = ("x86_64", "aarch64")


def config_ini(platform):
    cfg = {
        "id": APP_ID,
        "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER,
        "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True,
        "open_path": True,
        "resize": True,
        "maxmin": True,
        "width": 0,
        "height": 0,
        "help": HELP_URL,
        "version": VERSION,
        "beta": False,
        "low_version": "TOS7.0",
        "category": ["Utilities"],
        "depend": ["DockerEngine"],
        "relation": ["docker", "DockerEngine"],
        "platform": platform,
        "official": OFFICIAL_URL,
        "application_type": "docker",
        "system_id": "",
        "package": "",
        "compose_project": APP_ID,
        "user": APP_ID,
        "allow_open_in_mobile": False,
    }
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"


def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    lang = lang.replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.png").read_bytes()
    return {
        "config.ini": config_ini(platform),
        f"{APP_ID}.lang": lang,
        f"{APP_ID}.svg": icon,  # portal: .svg name, PNG content
        "docker-compose.yml": compose,
    }


def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))


def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{APP_ID}.tar.gz"
        write_tar(tar_path, render_files(platform))
        digest = hashlib.sha256(tar_path.read_bytes()).hexdigest()
        print(f"{platform} {tar_path} sha256={digest}")


if __name__ == "__main__":
    main()
