import json
from typing import List

import redis
from yt_dlp import YoutubeDL
from app.schema import PlaylistModel, VideoModel


class PlaylistRedisRepository:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client

    def read_playlist(self, playlist_id: str) -> PlaylistModel:
        playlist = self.redis.hgetall(f"playlists:{playlist_id}")

        if not playlist:
            return None

        playlist["videos"] = json.loads(playlist["videos"])
        return PlaylistModel(**playlist)

    def write_playlist(self, playlist: PlaylistModel) -> PlaylistModel:
        playlist_dump = playlist.model_dump()
        playlist_dump["videos"] = json.dumps(playlist_dump["videos"])
        self.redis.hset(f"playlists:{playlist.id}", mapping=playlist_dump)
        return playlist

    def delete_playlist(self, playlist_id: str):
        self.redis.delete(f"playlists:{playlist_id}")

    def get_all_playlist_keys(self) -> List[str]:
        return self.redis.keys("playlists:*")

    def read_all_playlists(self) -> List[PlaylistModel]:
        playlists = []

        for key in self.get_all_playlist_keys():
            playlists.append(self.read_playlist(key))

        return playlists


class PlaylistYtRepository:
    def __init__(self):
        self.yt_client = YoutubeDL({"extract_flat": True})

    def read_playlist(self, playlist_id: str) -> PlaylistModel:
        url = f"https://www.youtube.com/playlist?list={playlist_id}"

        data = self.yt_client.extract_info(url, download=False)
        playlist = PlaylistModel(**data)

        for entry in data["entries"]:
            playlist.videos.append(VideoModel(**entry))

        return playlist
