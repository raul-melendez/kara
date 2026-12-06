import base64
import uuid
from pathlib import Path

from mutagen.flac import Picture
from mutagen.oggopus import OggOpus

from .db import connect
from .models import Playlist, Track

exts = [".opus"]


class Loader:
    def __init__(self, share_dir: Path, music_dir: Path):
        self.music_dir = music_dir
        self.share_dir = share_dir
        self.cover_dir = self.share_dir / "covers"
        self.share_dir.mkdir(exist_ok=True)
        self.cover_dir.mkdir(exist_ok=True)

    def _get_paths(self) -> list[Path]:
        paths = []
        if self.music_dir.exists():
            files = [audio for audio in self.music_dir.rglob("*")]
            for file in files:
                if file.is_file() and file.suffix in exts:
                    paths.append(file)
        return paths

    def _save_cover(self, data: str | None) -> Path:
        if data:
            raw = base64.b64decode(data)
            pic = Picture(raw)
            cover_bytes = pic.data
            cover_path = self.cover_dir / f"{uuid.uuid4()!s}.jpeg"
            cover_path.touch(exist_ok=True)
            with cover_path.open("wb") as f:
                f.write(cover_bytes)
            return cover_path

    def _get_metadata(self) -> Playlist:
        tracks = []
        paths = self._get_paths()
        for path in paths:
            audio = OggOpus(path)
            tags = audio.tags
            cover = self._save_cover(tags.get("metadata_block_picture")[0])
            tracks.append(
                Track(
                    path=path,
                    title=tags.get("title"),
                    artists=tags.get("artist"),
                    album=tags.get("album"),
                    cover=cover,
                    lyrics="",
                )
            )
