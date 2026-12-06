from just_playback import Playback

from .models import PlaybackStatus, PlayerState, Playlist, Track


class Player:
    def __init__(self, playlist: Playlist):
        self.player: Playback
        self.playlist = playlist
        self.index = 0
        self.current_track: Track = self.playlist[self.index]

    def play(self) -> None:
        self.player.load_file(self.current_track)
        self.player.play()

    def pause(self) -> None:
        self.player.pause()

    def resume(self) -> None:
        self.player.resume()

    def next(self) -> None:
        self.index = (self.index + 1) % len(self.playlist)
        self.play()

    def prev(self) -> None:
        self.index = (self.index - 1) % len(self.playlist)
        self.play()

    def seek(self, position: float) -> None:
        self.player.seek(position)

    def open(self) -> None:
        self.player = Playback()

    def close(self) -> None:
        self.player.close()

    @property
    def status(self) -> PlaybackStatus:
        return PlaybackStatus(
            track=self.current_track,
            state=PlayerState.PLAYING if self.player.playing else PlayerState.PAUSED,
            position=self.player.curr_pos,
        )
