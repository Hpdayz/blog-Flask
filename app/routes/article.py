import os
import uuid
from flask import Blueprint, request, current_app, g, send_from_directory
from werkzeug.utils import secure_filename
from app.models.user import db
from app.models.article import Article
from app.models.category import Category
from app.utils.response import success, fail
from app.utils.auth import login_required

article_bp = Blueprint('article', __name__)

ALLOWED_IMAGE_EXT = {'jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp'}


def save_uploaded_image(file):
    """Save an uploaded image file. Returns the relative URL path."""
    ext = file.filename.rsplit('.', 1)[-1].lower()
    if ext not in ALLOWED_IMAGE_EXT:
        return None
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    return f'/uploads/{filename}'


def parse_form_image(form, field_name, existing_path=''):
    """
    Parse image from FormData: could be a file upload, an existing path string,
    or empty. Returns the image path to store.
    """
    file = form.get(field_name)
    if file and hasattr(file, 'filename') and file.filename:
        # New file upload
        result = save_uploaded_image(file)
        if result:
            return result
    # Not a file — could be a relative path string or empty
    value = request.form.get(field_name, '')
    if value:
        return value
    return existing_path


@article_bp.route('/my/article/list', methods=['GET'])
@login_required
def get_article_list():
    pagenum = request.args.get('pagenum', 1, type=int)
    pagesize = request.args.get('pagesize', 2, type=int)
    cate_id = request.args.get('cate_id', '', type=str)
    state = request.args.get('state', '', type=str)

    query = Article.query

    if cate_id and cate_id.strip():
        query = query.filter(Article.cate_id == int(cate_id))
    if state and state.strip():
        query = query.filter(Article.state == state)

    total = query.count()
    pagination = query.order_by(Article.id.desc()).paginate(
        page=pagenum, per_page=pagesize, error_out=False
    )
    articles = [a.to_dict() for a in pagination.items]

    return success(data=articles, total=total)


@article_bp.route('/my/article/info', methods=['GET'])
@login_required
def get_article_detail():
    article_id = request.args.get('id', type=int)
    if not article_id:
        return fail('文章ID不能为空')

    article = db.session.get(Article, article_id)
    if not article:
        return fail('文章不存在')

    return success(data=article.to_dict())


@article_bp.route('/my/article/add', methods=['POST'])
@login_required
def add_article():
    title = request.form.get('title', '').strip()
    content = request.form.get('content', '')
    cate_id = request.form.get('cate_id', type=int)
    state = request.form.get('state', '草稿')

    if not title:
        return fail('文章标题不能为空')
    if not cate_id:
        return fail('文章分类不能为空')

    category = db.session.get(Category, cate_id)
    if not category:
        return fail('分类不存在')

    cover_img = parse_form_image(request.files, 'cover_img')

    article = Article(
        title=title,
        content=content,
        cover_img=cover_img,
        cate_id=cate_id,
        author_id=g.user_id,
        state=state
    )
    db.session.add(article)
    db.session.commit()

    return success(message='添加文章成功')


@article_bp.route('/my/article/info', methods=['PUT'])
@login_required
def edit_article():
    article_id = request.form.get('id', type=int)
    if not article_id:
        return fail('文章ID不能为空')

    article = db.session.get(Article, article_id)
    if not article:
        return fail('文章不存在')

    title = request.form.get('title', '').strip()
    content = request.form.get('content', '')
    cate_id = request.form.get('cate_id', type=int)
    state = request.form.get('state', '')

    if title:
        article.title = title
    if content:
        article.content = content
    if cate_id:
        if not db.session.get(Category, cate_id):
            return fail('分类不存在')
        article.cate_id = cate_id
    if state:
        article.state = state

    cover_img = parse_form_image(request.files, 'cover_img', article.cover_img)
    article.cover_img = cover_img

    db.session.commit()
    return success(message='编辑文章成功')


@article_bp.route('/my/article/info', methods=['DELETE'])
@login_required
def delete_article():
    article_id = request.args.get('id', type=int)
    if not article_id:
        return fail('文章ID不能为空')

    article = db.session.get(Article, article_id)
    if not article:
        return fail('文章不存在')

    db.session.delete(article)
    db.session.commit()
    return success(message='删除文章成功')


@article_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
