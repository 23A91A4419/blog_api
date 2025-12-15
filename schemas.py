from pydantic import BaseModel, EmailStr

class AuthorBase(BaseModel):
    name: str
    email: EmailStr

class AuthorCreate(AuthorBase):
    pass

class AuthorResponse(AuthorBase):
    id: int

    class Config:
        from_attributes = True
class PostBase(BaseModel):
    title: str
    content: str

class PostCreate(PostBase):
    author_id: int

class PostResponse(PostBase):
    id: int
    author: AuthorResponse

    class Config:
        from_attributes = True
