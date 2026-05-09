from datetime import datetime
from app.models.user import db


class Article(db.Model):
    __tablename__ = 'articles'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, default='')
    cover_img = db.Column(db.String(255), default='')
    state = db.Column(db.String(10), default='草稿')
    cate_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pub_date = db.Column(db.DateTime, default=datetime.now)
    create_time = db.Column(db.DateTime, default=datetime.now)
    update_time = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    category = db.relationship('Category', backref='articles')
    author = db.relationship('User', backref='articles')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'cover_img': self.cover_img,
            'state': self.state,
            'cate_id': self.cate_id,
            'cate_name': self.category.cate_name if self.category else '',
            'author_id': self.author_id,
            'pub_date': self.pub_date.strftime('%Y-%m-%d %H:%M:%S') if self.pub_date else '',
        }
