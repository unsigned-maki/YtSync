import redis
from app.repository.playlist import PlaylistYtRepository, PlaylistRedisRepository

def sync_playlist(playlist_id: str):
    remote = yt.read_playlist(playlist_id)
    local = r.read_playlist(playlist_id)

    if len(remote.videos) < len(local.videos):
        video_map = {}
        missing_count = len(local.videos) - len(remote.videos)

        for video in remote.videos:
            video_map[video.id] = True

        for video in local.videos:
            if not video_map.get(video.id, False):
                missing_count -= 1
                video.remote_exists = False

            if missing_count == 0:
                break

        r.write_playlist(local)

    elif len(remote.videos) > len(local.videos):
        video_map = {}
        missing_count = len(remote.videos) - len(local.videos)

        for video in local.videos:
            video_map[video.id] = True

        for video in reversed(remote.videos):
            if not video_map.get(video.id, False):
                missing_count -= 1
                local.videos.append(video)

            if missing_count == 0:
                break

        r.write_playlist(local)


if __name__ == "__main__":
    yt = PlaylistYtRepository()
    r = PlaylistRedisRepository(redis.StrictRedis(host='localhost', port=6379, db=0, decode_responses=True))