import os
import re
import uuid
import base64
from flask import Blueprint, request, current_app, g
from app.models.user import db, User
from app.utils.response import success, fail
from app.utils.auth import generate_token, login_required

user_bp = Blueprint('user', __name__)


@user_bp.route('/api/reg', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '')

    if not username or not password:
        return fail('用户名和密码不能为空')
    if len(username) < 5 or len(username) > 10:
        return fail('用户名必须是5-10位的字符')
    if len(password) < 6 or len(password) > 15:
        return fail('密码必须是6-15位的非空字符')

    if User.query.filter_by(username=username).first():
        return fail('用户名已存在')

    user = User(username=username, nickname=username)
    user.password = password
    db.session.add(user)
    db.session.commit()

    return success(message='注册成功')


@user_bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '').strip()
    password = data.get('password', '')

    if not username or not password:
        return fail('用户名和密码不能为空')

    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return fail('用户名或密码错误')

    token = generate_token(user.id, user.username)
    return success(message='登录成功', token=token)


def _full_url(path):
    if not path:
        return ''
    return request.host_url.rstrip('/') + path


@user_bp.route('/my/userinfo', methods=['GET'])
@login_required
def get_userinfo():
    user = db.session.get(User, g.user_id)
    if not user:
        return fail('用户不存在', code=401), 401
    info = user.to_dict()
    info['user_pic'] = _full_url(info['user_pic'])
    return success(data=info)


@user_bp.route('/my/userinfo', methods=['PUT'])
@login_required
def update_userinfo():
    user = db.session.get(User, g.user_id)
    if not user:
        return fail('用户不存在', code=401), 401

    data = request.get_json()
    nickname = data.get('nickname', '').strip()
    email = data.get('email', '').strip()

    if nickname:
        user.nickname = nickname
    if email:
        user.email = email

    db.session.commit()
    return success(message='更新成功')


@user_bp.route('/my/update', methods=['PATCH'])
@login_required
def update_password():
    user = db.session.get(User, g.user_id)
    if not user:
        return fail('用户不存在', code=401), 401

    data = request.get_json()
    old_pwd = data.get('old_pwd', '')
    new_pwd = data.get('new_pwd', '')
    re_pwd = data.get('re_pwd', '')

    if not user.check_password(old_pwd):
        return fail('原密码错误')
    if new_pwd != re_pwd:
        return fail('两次输入密码不一致')
    if len(new_pwd) < 6 or len(new_pwd) > 15:
        return fail('密码必须是6-15位的非空字符')

    user.password = new_pwd
    db.session.commit()
    return success(message='密码修改成功')


@user_bp.route('/my/update/avatar', methods=['PATCH'])
@login_required
def update_avatar():
    user = db.session.get(User, g.user_id)
    if not user:
        return fail('用户不存在', code=401), 401

    img_data = None
    ext = 'png'

    # Check for file upload first, then base64 JSON
    file = request.files.get('avatar')
    if file and file.filename:
        ext = file.filename.rsplit('.', 1)[-1].lower()
        if ext not in ('jpg', 'jpeg', 'png', 'gif', 'webp'):
            return fail('不支持的图片格式')
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], f"{uuid.uuid4().hex}.{ext}")
        file.save(filepath)
    else:
        data = request.get_json(silent=True)
        if not data or not data.get('avatar'):
            return fail('未选择文件')

        avatar_str = data['avatar']
        # Parse data:image/png;base64,xxxxx
        match = re.match(r'^data:image/(\w+);base64,(.+)', avatar_str)
        if not match:
            return fail('图片格式不正确')
        ext = match.group(1).lower()
        if ext not in ('jpg', 'jpeg', 'png', 'gif', 'webp'):
            return fail('不支持的图片格式')
        try:
            img_data = base64.b64decode(match.group(2))
        except Exception:
            return fail('图片数据解析失败')

        filename = f"{uuid.uuid4().hex}.{ext}"
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, 'wb') as f:
            f.write(img_data)

    user.user_pic = f'/uploads/{os.path.basename(filepath)}'
    db.session.commit()
    return success(data={'user_pic': _full_url(user.user_pic)}, message='头像更新成功')
