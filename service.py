from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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


async def post_accounts(
    request: Request,
    db: Session,
    raw_data: schemas.PostAccounts,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    current_balance: float = raw_data.current_balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "type": type,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "current_balance": current_balance,
    }
    new_accounts = models.Accounts(**record_to_be_added)
    db.add(new_accounts)
    db.commit()
    # db.refresh(new_accounts)
    accounts_inserted_record = new_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_inserted_record": accounts_inserted_record},
    }
    return res


async def put_categories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCategoriesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        # db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def get_budgets(request: Request, db: Session):

    query = db.query(models.Budgets)

    budgets_all = query.all()
    budgets_all = (
        [new_data.to_dict() for new_data in budgets_all] if budgets_all else budgets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_all": budgets_all},
    }
    return res


async def put_accounts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAccountsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    current_balance: float = raw_data.current_balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))
    accounts_edited_record = query.first()

    if accounts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "current_balance": current_balance,
        }.items():
            setattr(accounts_edited_record, key, value)

        db.commit()

        # db.refresh(accounts_edited_record)

        accounts_edited_record = (
            accounts_edited_record.to_dict()
            if hasattr(accounts_edited_record, "to_dict")
            else vars(accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_edited_record": accounts_edited_record},
    }
    return res


async def delete_accounts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        accounts_deleted = record_to_delete.to_dict()
    else:
        accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_deleted": accounts_deleted},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    user_id: Union[int, float] = raw_data.user_id
    account_id: Union[int, float] = raw_data.account_id
    category_id: Union[int, float] = raw_data.category_id
    amount: float = raw_data.amount
    type: str = raw_data.type
    transaction_date_dt: datetime.date = convert_to_datetime(
        raw_data.transaction_date_dt
    )
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "user_id": user_id,
        "account_id": account_id,
        "category_id": category_id,
        "created_at_dt": created_at_dt,
        "transaction_date_dt": transaction_date_dt,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    # db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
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
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "last_name": last_name,
        "first_name": first_name,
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


async def get_accounts(request: Request, db: Session):

    query = db.query(models.Accounts)

    accounts_all = query.all()
    accounts_all = (
        [new_data.to_dict() for new_data in accounts_all]
        if accounts_all
        else accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_all": accounts_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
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


async def post_budgets(
    request: Request,
    db: Session,
    raw_data: schemas.PostBudgets,
):
    user_id: Union[int, float] = raw_data.user_id
    category_id: Union[int, float] = raw_data.category_id
    monthly_limit: float = raw_data.monthly_limit
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    current_spent: float = raw_data.current_spent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "category_id": category_id,
        "created_at_dt": created_at_dt,
        "current_spent": current_spent,
        "monthly_limit": monthly_limit,
        "start_date_dt": start_date_dt,
    }
    new_budgets = models.Budgets(**record_to_be_added)
    db.add(new_budgets)
    db.commit()
    # db.refresh(new_budgets)
    budgets_inserted_record = new_budgets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_inserted_record": budgets_inserted_record},
    }
    return res


async def get_categories(request: Request, db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_categories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def get_accounts_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    accounts_one = query.first()

    accounts_one = (
        (
            accounts_one.to_dict()
            if hasattr(accounts_one, "to_dict")
            else vars(accounts_one)
        )
        if accounts_one
        else accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_one": accounts_one},
    }
    return res


async def get_budgets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    budgets_one = query.first()

    budgets_one = (
        (
            budgets_one.to_dict()
            if hasattr(budgets_one, "to_dict")
            else vars(budgets_one)
        )
        if budgets_one
        else budgets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_one": budgets_one},
    }
    return res


async def post_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostCategories,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    type: str = raw_data.type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "type": type,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    # db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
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
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "last_name": last_name,
            "first_name": first_name,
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


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    account_id: Union[int, float] = raw_data.account_id
    category_id: Union[int, float] = raw_data.category_id
    amount: float = raw_data.amount
    type: str = raw_data.type
    transaction_date_dt: datetime.date = convert_to_datetime(
        raw_data.transaction_date_dt
    )
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "user_id": user_id,
            "account_id": account_id,
            "category_id": category_id,
            "created_at_dt": created_at_dt,
            "transaction_date_dt": transaction_date_dt,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        # db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def put_budgets_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBudgetsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    category_id: Union[int, float] = raw_data.category_id
    monthly_limit: float = raw_data.monthly_limit
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    current_spent: float = raw_data.current_spent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))
    budgets_edited_record = query.first()

    if budgets_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "category_id": category_id,
            "created_at_dt": created_at_dt,
            "current_spent": current_spent,
            "monthly_limit": monthly_limit,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(budgets_edited_record, key, value)

        db.commit()

        # db.refresh(budgets_edited_record)

        budgets_edited_record = (
            budgets_edited_record.to_dict()
            if hasattr(budgets_edited_record, "to_dict")
            else vars(budgets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_edited_record": budgets_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def delete_budgets_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Budgets)
    query = query.filter(and_(models.Budgets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        budgets_deleted = record_to_delete.to_dict()
    else:
        budgets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budgets_deleted": budgets_deleted},
    }
    return res


async def delete_categories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res
