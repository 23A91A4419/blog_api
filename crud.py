from sqlalchemy.orm import Session
import models
import schemas

def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(
        name=author.name,
        email=author.email
    )
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author

def get_authors(db: Session):
    return db.query(models.Author).all()

def get_author_by_id(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()

def delete_author(db: Session, author_id: int):
    author = get_author_by_id(db, author_id)
    if author:
        db.delete(author)
        db.commit()
    return author
def create_post(db: Session, post: schemas.PostCreate):
    author = db.query(models.Author).filter(
        models.Author.id == post.author_id
    ).first()

    if not author:
        return None

    db_post = models.Post(
        title=post.title,
        content=post.content,
        author_id=post.author_id
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_posts(db: Session):
    return db.query(models.Post).all()

def get_post_by_id(db: Session, post_id: int):
    return db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

def get_posts_by_author(db: Session, author_id: int):
    return db.query(models.Post).filter(
        models.Post.author_id == author_id
    ).all()

def delete_post(db: Session, post_id: int):
    post = get_post_by_id(db, post_id)
    if post:
        db.delete(post)
        db.commit()
    return post
