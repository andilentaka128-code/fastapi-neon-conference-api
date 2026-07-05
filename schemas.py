from pydantic import BaseModel
from datetime import datetime
from typing import List


class TalkBase(BaseModel):
    title: str
    description: str
    start_time: datetime
    end_time: datetime


class TalkCreate(TalkBase):
    speaker_id: int


class Talk(TalkBase):
    id: int
    speaker_id: int

    class Config:
        from_attributes = True


class SpeakerBase(BaseModel):
    name: str
    bio: str
    company: str


class SpeakerCreate(SpeakerBase):
    pass


class Speaker(SpeakerBase):
    id: int
    talks: List[Talk] = []

    class Config:
        from_attributes = True


class SpeakerWithTalks(Speaker):
    talks: List[Talk]