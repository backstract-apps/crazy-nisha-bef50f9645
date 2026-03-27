from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_game_saves(request: Request, db: Session):

    query = db.query(models.GameSaves)

    game_saves_all = query.all()
    game_saves_all = (
        [new_data.to_dict() for new_data in game_saves_all]
        if game_saves_all
        else game_saves_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_all": game_saves_all},
    }
    return res


async def get_game_saves_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))

    game_saves_one = query.first()

    game_saves_one = (
        (
            game_saves_one.to_dict()
            if hasattr(game_saves_one, "to_dict")
            else vars(game_saves_one)
        )
        if game_saves_one
        else game_saves_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_one": game_saves_one},
    }
    return res


async def post_game_saves(
    request: Request,
    db: Session,
    raw_data: schemas.PostGameSaves,
):
    user_id: Union[int, float] = raw_data.user_id
    current_level: Union[int, float] = raw_data.current_level
    health: Union[int, float] = raw_data.health
    ammo_json: str = raw_data.ammo_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "health": health,
        "user_id": user_id,
        "ammo_json": ammo_json,
        "created_at_dt": created_at_dt,
        "current_level": current_level,
    }
    new_game_saves = models.GameSaves(**record_to_be_added)
    db.add(new_game_saves)
    db.commit()
    # db.refresh(new_game_saves)
    game_saves_inserted_record = new_game_saves.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_inserted_record": game_saves_inserted_record},
    }
    return res


async def put_game_saves_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGameSavesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    current_level: Union[int, float] = raw_data.current_level
    health: Union[int, float] = raw_data.health
    ammo_json: str = raw_data.ammo_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))
    game_saves_edited_record = query.first()

    if game_saves_edited_record:
        for key, value in {
            "id": id,
            "health": health,
            "user_id": user_id,
            "ammo_json": ammo_json,
            "created_at_dt": created_at_dt,
            "current_level": current_level,
        }.items():
            setattr(game_saves_edited_record, key, value)

        db.commit()

        # db.refresh(game_saves_edited_record)

        game_saves_edited_record = (
            game_saves_edited_record.to_dict()
            if hasattr(game_saves_edited_record, "to_dict")
            else vars(game_saves_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_edited_record": game_saves_edited_record},
    }
    return res


async def delete_game_saves_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.GameSaves)
    query = query.filter(and_(models.GameSaves.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        game_saves_deleted = record_to_delete.to_dict()
    else:
        game_saves_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"game_saves_deleted": game_saves_deleted},
    }
    return res


async def get_analytics(request: Request, db: Session):

    query = db.query(models.Analytics)

    analytics_all = query.all()
    analytics_all = (
        [new_data.to_dict() for new_data in analytics_all]
        if analytics_all
        else analytics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_all": analytics_all},
    }
    return res


async def get_analytics_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Analytics)
    query = query.filter(and_(models.Analytics.id == id))

    analytics_one = query.first()

    analytics_one = (
        (
            analytics_one.to_dict()
            if hasattr(analytics_one, "to_dict")
            else vars(analytics_one)
        )
        if analytics_one
        else analytics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_one": analytics_one},
    }
    return res


async def post_analytics(
    request: Request,
    db: Session,
    raw_data: schemas.PostAnalytics,
):
    user_id: Union[int, float] = raw_data.user_id
    event_type: str = raw_data.event_type
    level_id: Union[int, float] = raw_data.level_id
    event_value: str = raw_data.event_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "level_id": level_id,
        "event_type": event_type,
        "event_value": event_value,
        "created_at_dt": created_at_dt,
    }
    new_analytics = models.Analytics(**record_to_be_added)
    db.add(new_analytics)
    db.commit()
    # db.refresh(new_analytics)
    analytics_inserted_record = new_analytics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_inserted_record": analytics_inserted_record},
    }
    return res


async def put_analytics_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAnalyticsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    event_type: str = raw_data.event_type
    level_id: Union[int, float] = raw_data.level_id
    event_value: str = raw_data.event_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Analytics)
    query = query.filter(and_(models.Analytics.id == id))
    analytics_edited_record = query.first()

    if analytics_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "level_id": level_id,
            "event_type": event_type,
            "event_value": event_value,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(analytics_edited_record, key, value)

        db.commit()

        # db.refresh(analytics_edited_record)

        analytics_edited_record = (
            analytics_edited_record.to_dict()
            if hasattr(analytics_edited_record, "to_dict")
            else vars(analytics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_edited_record": analytics_edited_record},
    }
    return res


async def delete_analytics_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Analytics)
    query = query.filter(and_(models.Analytics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_deleted = record_to_delete.to_dict()
    else:
        analytics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_deleted": analytics_deleted},
    }
    return res


async def get_leaderboards(request: Request, db: Session):

    query = db.query(models.Leaderboards)

    leaderboards_all = query.all()
    leaderboards_all = (
        [new_data.to_dict() for new_data in leaderboards_all]
        if leaderboards_all
        else leaderboards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboards_all": leaderboards_all},
    }
    return res


async def get_leaderboards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leaderboards)
    query = query.filter(and_(models.Leaderboards.id == id))

    leaderboards_one = query.first()

    leaderboards_one = (
        (
            leaderboards_one.to_dict()
            if hasattr(leaderboards_one, "to_dict")
            else vars(leaderboards_one)
        )
        if leaderboards_one
        else leaderboards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboards_one": leaderboards_one},
    }
    return res


async def post_leaderboards(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaderboards,
):
    user_id: Union[int, float] = raw_data.user_id
    level_id: Union[int, float] = raw_data.level_id
    score: Union[int, float] = raw_data.score
    time_ms: Union[int, float] = raw_data.time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "score": score,
        "time_ms": time_ms,
        "user_id": user_id,
        "level_id": level_id,
        "created_at_dt": created_at_dt,
    }
    new_leaderboards = models.Leaderboards(**record_to_be_added)
    db.add(new_leaderboards)
    db.commit()
    # db.refresh(new_leaderboards)
    leaderboards_inserted_record = new_leaderboards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboards_inserted_record": leaderboards_inserted_record},
    }
    return res


async def put_leaderboards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaderboardsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    level_id: Union[int, float] = raw_data.level_id
    score: Union[int, float] = raw_data.score
    time_ms: Union[int, float] = raw_data.time_ms
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Leaderboards)
    query = query.filter(and_(models.Leaderboards.id == id))
    leaderboards_edited_record = query.first()

    if leaderboards_edited_record:
        for key, value in {
            "id": id,
            "score": score,
            "time_ms": time_ms,
            "user_id": user_id,
            "level_id": level_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(leaderboards_edited_record, key, value)

        db.commit()

        # db.refresh(leaderboards_edited_record)

        leaderboards_edited_record = (
            leaderboards_edited_record.to_dict()
            if hasattr(leaderboards_edited_record, "to_dict")
            else vars(leaderboards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboards_edited_record": leaderboards_edited_record},
    }
    return res


async def delete_leaderboards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Leaderboards)
    query = query.filter(and_(models.Leaderboards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaderboards_deleted = record_to_delete.to_dict()
    else:
        leaderboards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboards_deleted": leaderboards_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    username: str = raw_data.username
    total_score: Union[int, float] = raw_data.total_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "username": username,
        "total_score": total_score,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    username: str = raw_data.username
    total_score: Union[int, float] = raw_data.total_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "username": username,
            "total_score": total_score,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
