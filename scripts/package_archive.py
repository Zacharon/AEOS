"""Byte-level ZIP and manifest operations for the repository's versioned packages."""
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import zipfile


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def render_archive(payload, *, timestamp):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, raw in sorted(payload.items()):
            info = zipfile.ZipInfo(path, date_time=timestamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, raw, compresslevel=9)
    return buffer.getvalue()


def archive_members(raw):
    """Validate all names/identities/bounds before ANY extraction effect."""
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        infos = z.infolist()
        if len(infos) > 100 or sum(i.file_size for i in infos) > 5_000_000:
            raise ValueError("Archive exceeds candidate bounds")
        seen, members = set(), {}
        for i in infos:
            p = i.orig_filename
            if (not p or "\\" in p or "\x00" in p or p.startswith("/") or ":" in p
                or any(part in {"", ".", ".."} or part.endswith((".", " "))
                       or getattr(os.path, "isreserved", lambda _: False)(part) for part in p.split("/"))
                or p.casefold() in seen or i.is_dir()
                or stat.S_IFMT(i.external_attr >> 16) not in {0, stat.S_IFREG}):
                raise ValueError("Unsafe archive entry: " + p)
            seen.add(p.casefold())
            members[p] = z.read(i)
        if "MANIFEST.json" not in members:
            raise ValueError("Archive lacks manifest")
        for p in members:
            if any(parent.as_posix().casefold() in seen for parent in Path(p).parents if parent != Path(".")):
                raise ValueError("Archive file/directory conflict")
        manifest = json.loads(members["MANIFEST.json"])
        rows = manifest["files"]
        if len({r["path"].casefold() for r in rows}) != len(rows):
            raise ValueError("Duplicate manifest entries")
        if set(members) != {r["path"] for r in rows} | {"MANIFEST.json"}:
            raise ValueError("Archive/manifest file set differs")
        for row in rows:
            raw = members[row["path"]]
            if len(raw) != row["bytes"] or sha(raw) != row["sha256"]:
                raise ValueError("Archive payload drift: " + row["path"])
        return members


def extract(raw, destination):
    members = archive_members(raw)
    if destination.exists():
        raise ValueError("Use a new extraction directory")
    destination.mkdir()
    for path, content in members.items():
        out = destination / path
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("xb") as f:
            f.write(content)
    return members
