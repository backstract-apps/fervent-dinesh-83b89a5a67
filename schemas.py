from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any


class ReadAppUserAnalytics(BaseModel):
    id: int
    session_id: str
    action: str
    version: Optional[str]=None
    timestamp: Any
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: Any
    class Config:
        from_attributes = True


class QuoteItems(BaseModel):
    id: int
    quote_id: int
    description: str
    quantity: float
    unit_price: float
    line_total: float


class ReadQuoteItems(BaseModel):
    id: int
    quote_id: int
    description: str
    quantity: float
    unit_price: float
    line_total: float
    class Config:
        from_attributes = True


class Quotes(BaseModel):
    id: int
    user_id: int
    slug: str
    client_name: str
    client_email: str
    job_address: str
    service_date: Optional[str]=None
    subtotal: float
    gst: float
    total: float
    status: str
    created_at: Optional[str]=None


class ReadQuotes(BaseModel):
    id: int
    user_id: int
    slug: str
    client_name: str
    client_email: str
    job_address: str
    service_date: Optional[str]=None
    subtotal: float
    gst: float
    total: float
    status: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    id: int
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostQuotes(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    slug: str = Field(..., max_length=20)
    client_name: str = Field(..., max_length=150)
    client_email: str = Field(..., max_length=255)
    job_address: str = Field(..., max_length=100)
    service_date: Optional[str]=None
    subtotal: Any = Field(...)
    gst: Any = Field(...)
    total: Any = Field(...)
    status: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutQuotesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    slug: str = Field(..., max_length=20)
    client_name: str = Field(..., max_length=150)
    client_email: str = Field(..., max_length=255)
    job_address: str = Field(..., max_length=100)
    service_date: Optional[str]=None
    subtotal: Any = Field(...)
    gst: Any = Field(...)
    total: Any = Field(...)
    status: str = Field(..., max_length=20)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppUserAnalytics(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostQuoteItems(BaseModel):
    id: Union[int, float] = Field(...)
    quote_id: Union[int, float] = Field(...)
    description: str = Field(..., max_length=100)
    quantity: Any = Field(...)
    unit_price: Any = Field(...)
    line_total: Any = Field(...)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppUserAnalyticsId(BaseModel):
    id: Union[int, float] = Field(...)
    session_id: str = Field(..., max_length=100)
    action: str = Field(..., max_length=100)
    version: Optional[str]=None
    timestamp: str = Field(..., max_length=100)
    user_agent: Optional[str]=None
    locale: Optional[str]=None
    location: Optional[str]=None
    referrer: Optional[str]=None
    pathname: Optional[str]=None
    href: Optional[str]=None
    created_at: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutQuoteItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    quote_id: Union[int, float] = Field(...)
    description: str = Field(..., max_length=100)
    quantity: Any = Field(...)
    unit_price: Any = Field(...)
    line_total: Any = Field(...)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetQuotesIdQueryParams(BaseModel):
    """Query parameter validation for get_quotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for get_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQuoteItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_quote_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppUserAnalyticsIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_user_analytics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_quotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuoteItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_quote_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
