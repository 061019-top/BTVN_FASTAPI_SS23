from pydantic import BaseModel


class ResourceCreate(BaseModel):
    title: str
    description: str
    url: str
    is_published: bool = False


class ResourcePublish(BaseModel):
    is_published: bool


class ResourceResponse(BaseModel):
    id: int
    title: str
    description: str
    url: str
    is_published: bool
    created_by: str
