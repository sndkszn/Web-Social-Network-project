from pydantic import BaseModel
from datetime import datetime
        
class UserBase(BaseModel):
    name: str
    age: int
        
    
class User(UserBase):
    id: int
    
    class Config:
        from_attributes = True
        
        
class UserCreate(UserBase):
    username: str
    password: str
        
class UserResponse(UserBase):
    id: int
    username: str

    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token: str
    token_type: str
    
class TokenData(BaseModel):
    username: str | None = None
        
class PostBase(BaseModel):
    title: str
    body: str
    
    
class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id: int
    author: UserResponse
    author_id: int
    likes_count: int = 0
    comment_count: int = 0
    is_liked: bool = False
    
    class Config:
        from_attributes = True
        
class MessageResponse(BaseModel):
    ok: bool
    message: str
    
class CommentCreate(BaseModel):
    text: str

class CommentResponse(BaseModel):
    id: int
    text: str
    post_id: int
    author: UserResponse
    
    class Config:
        from_attributes = True
    
