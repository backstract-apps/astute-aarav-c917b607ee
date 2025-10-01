from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None
    class Config:
        from_attributes = True


class Providers(BaseModel):
    name: Optional[str]=None
    services_offered: Optional[str]=None
    contact_details: Optional[str]=None


class ReadProviders(BaseModel):
    name: Optional[str]=None
    services_offered: Optional[str]=None
    contact_details: Optional[str]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    user_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None


class ReadAppointments(BaseModel):
    user_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_datetime: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    contact_info: Optional[str]=None

    class Config:
        from_attributes = True



class PutProvidersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    services_offered: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostProviders(BaseModel):
    name: Optional[str]=None
    services_offered: Optional[str]=None
    contact_details: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    user_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    provider_id: Optional[int]=None
    appointment_datetime: Optional[str]=None

    class Config:
        from_attributes = True

