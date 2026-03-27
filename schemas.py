from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    total_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    total_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    ammo_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    ammo_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Leaderboards(BaseModel):
    user_id: Optional[Union[int, float]]=None
    level_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLeaderboards(BaseModel):
    user_id: Optional[Union[int, float]]=None
    level_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Analytics(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    level_id: Optional[Union[int, float]]=None
    event_value: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAnalytics(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    level_id: Optional[Union[int, float]]=None
    event_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostGameSaves(BaseModel):
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    ammo_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameSavesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    current_level: Optional[Union[int, float]]=None
    health: Optional[Union[int, float]]=None
    ammo_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalytics(BaseModel):
    user_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    level_id: Optional[Union[int, float]]=None
    event_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    level_id: Optional[Union[int, float]]=None
    event_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboards(BaseModel):
    user_id: Optional[Union[int, float]]=None
    level_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    level_id: Optional[Union[int, float]]=None
    score: Optional[Union[int, float]]=None
    time_ms: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    total_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    total_score: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetGameSavesIdQueryParams(BaseModel):
    """Query parameter validation for get_game_saves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameSavesIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_saves_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardsIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
