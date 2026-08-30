from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List, Annotated, Dict

from schemas import UserCreate, UserResponse, Token, PostCreate, PostResponse, User as DbUser, MessageResponse, CommentCreate, CommentResponse
import models
from models import User, Post, Like, Comment
import auth
import database

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = database.session_local()
    try:
        yield db
    finally:
        db.close()

@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing_user = (
        db.query(models.User).filter(models.User.username == user_data.username).first()
    )
    if existing_user:
        raise HTTPException(
            status_code=400, detail="User with this nickname already exist!"
        )

    hashed_pwd = auth.hash_password(user_data.password)

    db_user = models.User(
        username=user_data.username,
        hashed_password=hashed_pwd,
        name=user_data.name,
        age=user_data.age,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@app.post("/login", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db),
):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()

    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный логин или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/users/me", response_model=UserResponse)
async def read_users_me(
    current_user: Annotated[models.User, Depends(auth.get_current_user)]
):
    return current_user

@app.get("/users/{user_id}", response_model=UserResponse)
async def read_users(
    user_id:int,db: Session = Depends(get_db)
):
    db_user=db.query(User).filter(User.id==user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

 
@app.delete("/users/delete_account", response_model=MessageResponse)
async def delete_account(
    current_user: Annotated[models.User, Depends(auth.get_current_user)],db: Session = Depends(get_db)):
    db.query(models.Post).filter(models.Post.author_id == current_user.id).delete()
    user_to_delete = db.merge(current_user)
    db.delete(user_to_delete)
    db.commit()
    return {"ok": True, "message": "account has deleted"}
 
 
@app.get("/users/", response_model=List[DbUser])
async def users(db: Session = Depends(get_db)):
    return db.query(User).all()
 
 
@app.post("/posts/", response_model=PostResponse)
async def create_post(post: PostCreate,
    current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db))-> PostResponse:
        db_post = models.Post(title=post.title, body=post.body, author_id=current_user.id)
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post
    
    
@app.patch("/posts/{post_id}/{body}", response_model=PostResponse)
async def edit_post_body(post_id: int, body: str, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    if db_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="You don't have permission to edit this post")
    db_post.body=body
    db.commit()
    db.refresh(db_post)
    return db_post


@app.patch("/posts/{post_id}/{title}", response_model=PostResponse)
async def edit_post_title(post_id: int, title: str, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    if db_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="You don't have permission to edit this post")
    db_post.title=title
    db.commit()
    db.refresh(db_post)
    return db_post
 
@app.delete("/posts/{post_id}", response_model=MessageResponse)
async def delete_post(post_id: int,
    current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
        db_post = db.query(models.Post).filter(models.Post.id==post_id).first()
        if not db_post:
            raise HTTPException(status_code=404, detail="Post not found")
        if db_post.author_id != current_user.id:
            raise HTTPException(status_code=403, detail="You dont have enough rights")
        db.delete(db_post)
        db.commit()
        return {"ok": True, "message": "post has deleted"}
    
 
@app.get("/posts/", response_model=List[PostResponse])
async def posts(current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_posts = db.query(models.Post).all()
    result = []
    for post in db_posts:
        user_liked = any(like.user_id == current_user.id for like in post.likes)
        post_dto = PostResponse.model_validate(post)
        post_dto.is_liked = user_liked
        result.append(post_dto)
    return result
 
@app.get("/posts/{username}", response_model=List[PostResponse])
async def posts_username(username: str, db: Session = Depends(get_db)):
    db_user=db.query(User).filter(models.User.username==username).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db.query(models.Post).filter(models.Post.author_id == db_user.id).all()


@app.post("/posts/{post_id}/likes", response_model=MessageResponse)
async def like(post_id: int, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db))-> PostResponse:
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    db_like = db.query(models.Like).filter(
    models.Like.post_id == post_id,
    models.Like.user_id == current_user.id
).first()
    if db_like is None:
        like = models.Like(post_id=post_id, user_id=current_user.id)
        is_liked = True
        db.add(like)
        db.commit()
        db.refresh(like)
        return {"ok": True, "message": "You liked a post"}
        
    else:
        db.delete(db_like)
        db.commit()
        
    return {"ok": False, "message": "You return your like"}

@app.post("/posts/{post_id}/comment", response_model=CommentResponse)
async def post_comment(text: str, post_id: int, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    comment = models.Comment(post_id=post_id, author_id=current_user.id, text=text)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment

@app.patch("/posts/{post_id}/comment/{comment_id}", response_model=CommentResponse)
async def edit_comment(comment_id: int, text: str, post_id: int, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    db_comment = db.query(models.Comment).filter(models.Comment.id == comment_id, models.Comment.post_id==post_id).first()
    if db_comment is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    if db_comment.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="You don't have permission to edit this comment")
    db_comment.text=text
    db.commit()
    db.refresh(db_comment)
    return db_comment

@app.delete("/posts/{post_id}/comment/{comment_id}", response_model=MessageResponse)
async def delete_comment(post_id: int, comment_id: int, current_user: Annotated[models.User, Depends(auth.get_current_user)],
    db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    delete = db.query(models.Comment).filter(models.Comment.post_id == post_id, models.Comment.id == comment_id).first()
    db.delete(delete)
    db.commit()
    return {"ok": True, "message": "You have deleted the comment"}


@app.get("/posts/{post_id}/comments", response_model=List[CommentResponse])
async def get_comments(post_id: int, db: Session = Depends(get_db)):
    return db.query(models.Comment).filter(models.Comment.post_id == post_id).all()