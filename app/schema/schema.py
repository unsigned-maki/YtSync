from typing import List, Annotated, Literal
from pydantic import BaseModel, Field, model_validator, field_validator


class VideoModel(BaseModel):
    id: str = Field(frozen=True)
    title: str = Field(frozen=True)
    uploader_id: str = Field(frozen=True, default="Unknown")
    uploader: str = Field(frozen=True)
    channel_id: str = Field(frozen=True)
    channel: str = Field(frozen=True)
    remote_exists: bool = Field(frozen=False, default=True)

class PlaylistModel(BaseModel):
    id: str = Field(frozen=True)
    title: str = Field(frozen=True)
    uploader_id: str = Field(frozen=True, default="Unknown")
    uploader: str = Field(frozen=True)
    channel_id: str = Field(frozen=True)
    channel: str = Field(frozen=True)
    type: Literal["video", "audio"] = Field(frozen=True, default="video")
    format: Literal["webm", "mp4", "m4a", "mp3"] = Field(frozen=True, default="webm")
    preferred_acodec: Literal["opus", "mp4a"] = Field(frozen=True, default="opus")
    preferred_vcodec: Literal["vp9", "avc1", "av01"] = Field(frozen=True, default="av01")
    resolution: Literal["360p", "480p", "720p", "1080p", "1440p", "4K"] = Field(frozen=True, default="1080p")
    videos: list[VideoModel] = Field(frozen=False, default=[])

    @model_validator(mode="before")
    def codec_compatibility_validation(cls, data):
        if not isinstance(data, dict):
            raise ValueError("Dict was expected to initialize playlist object.")

        if data.get("type", "video") == "video":
            match data.get("format", "webm"):
                case "webm":
                    if data.get("preferred_acodec", "opus") != "opus":
                        raise ValueError("Audio codec for WEBM must be Opus.")
                    if data.get("preferred_vcodec", "av01") == "avc1":
                        raise ValueError("Audio codec for WEBM must be VP9 or AV1.")
                case "mp4":
                    if data.get("preferred_vcodec", "av01") == "vp9":
                        raise ValueError("VP9 is not widely supported for use in MP4.")
                case _:
                    raise ValueError("Invalid format for type \"Video\".")

            return data

        elif data["type"] == "audio":
            match data["format"]:
                case "webm":
                    if data.get("preferred_acodec", "opus") != "opus":
                        raise ValueError("Audio codec for WEBM must be Opus.")
                case "m4a":
                    if data.get("preferred_acodec", "opus") != "mp4a":
                        raise ValueError("Audio codec for M4A must be AAC.")
                case "mp3":
                    pass
                case _:
                    raise ValueError("Invalid format for type \"Audio\".")

            return data

        else:
            raise ValueError("Invalid playlist type.")

    @field_validator("resolution", mode="after")
    def resolution_compatibility_validation(cls, v, info):
        if info.data["preferred_vcodec"] == "avc1":
            if v == "1440p" or v == "4K":
                raise ValueError("H.264 video codec is not recommended for videos with higher resolution.")

        return v