from sqlalchemy import Column, Integer, String,ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True,index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    name = Column(String,index=True)
    age = Column(Integer)
    
    posts = relationship("Post", back_populates="author")
    
    
class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True,index=True)
    title = Column(String,index=True)
    body = Column(String)
    author_id = Column(Integer, ForeignKey("users.id"))
    
    author = relationship("User")
    likes = relationship("Like", back_populates="post",cascade="all, delete-orphan")
    comment = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    
    @property
    def likes_count(self) -> int:
        return len(self.likes)
    
    @property
    def comment_count(self) -> int:
        return len(self.comment)
    
class Like(Base):
    __tablename__ = "likes"
    __table_args__ = (UniqueConstraint("post_id", "user_id"),)
    
    id = Column(Integer, primary_key=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    
    post = relationship("Post", back_populates="likes")
    user = relationship("User")
    
    
class Comment(Base):
    
    __tablename__ = "comments"
    
    id =Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    author_id = Column(Integer, ForeignKey("users.id"))
    text = Column(String)
    
    post = relationship("Post", back_populates="comment")
    author = relationship("User")
     
     