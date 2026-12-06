from dataclasses import dataclass
from enum import Enum
from pathlib import Path


class PlayerState(Enum):
    PLAYING = "playing"
    PAUSED = "paused"


@dataclass
class LyricsLine:
    text: str
    time: float


@dataclass
class Track:
    index: int
    path: Path
    title: str
    artists: list[str] | None
    album: str | None
    cover: Path | None
    lyrics: list[LyricsLine]


@dataclass
class PlaybackStatus:
    track: Track
    state: PlayerState
    position: float


@dataclass
class Playlist:
    tracks: list[Track]
