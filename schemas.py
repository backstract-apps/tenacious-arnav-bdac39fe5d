from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    type: Optional[str]=None
    current_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAccounts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    type: Optional[str]=None
    current_balance: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    account_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    transaction_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    account_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    transaction_date_dt: Optional[datetime.date]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Budgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[float]=None
    start_date_dt: Optional[datetime.date]=None
    current_spent: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadBudgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    monthly_limit: Optional[float]=None
    start_date_dt: Optional[datetime.date]=None
    current_spent: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAccounts(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    type: Optional[str]=None
    current_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    type: Optional[str]=None
    current_balance: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[Any]=None
    account_id: Optional[Any]=None
    category_id: Optional[Any]=None
    amount: Optional[Any]=None
    type: Optional[str]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBudgets(BaseModel):
    user_id: Optional[Any]=None
    category_id: Optional[Any]=None
    monthly_limit: Optional[Any]=None
    start_date_dt: Optional[Any]=None
    current_spent: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    account_id: Optional[Any]=None
    category_id: Optional[Any]=None
    amount: Optional[Any]=None
    type: Optional[str]=None
    transaction_date_dt: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBudgetsId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    category_id: Optional[Any]=None
    monthly_limit: Optional[Any]=None
    start_date_dt: Optional[Any]=None
    current_spent: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for get_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
