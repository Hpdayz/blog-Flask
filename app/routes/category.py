from flask import Blueprint, request
from app.models.user import db
from app.models.category import Category
from app.utils.response import success, fail
from app.utils.auth import login_required

category_bp = Blueprint('category', __name__)


@category_bp.route('/my/cate/list', methods=['GET'])
@login_required
def get_cate_list():
    categories = Category.query.order_by(Category.id).all()
    return success(data=[c.to_dict() for c in categories])


@category_bp.route('/my/cate/add', methods=['POST'])
@login_required
def add_cate():
    data = request.get_json()
    cate_name = data.get('cate_name', '').strip()
    cate_alias = data.get('cate_alias', '').strip()

    if not cate_name:
        return fail('分类名称不能为空')
    if not cate_alias:
        return fail('分类别名不能为空')
    if len(cate_name) > 10:
        return fail('分类名称必须是1-10位非空字符')
    if len(cate_alias) > 15:
        return fail('分类别名必须是1-15位字母或数字')

    existing = Category.query.filter_by(cate_name=cate_name).first()
    if existing:
        return fail('分类名称已存在')

    category = Category(cate_name=cate_name, cate_alias=cate_alias)
    db.session.add(category)
    db.session.commit()

    return success(message='添加分类成功')


@category_bp.route('/my/cate/info', methods=['PUT'])
@login_required
def edit_cate():
    data = request.get_json()
    cate_id = data.get('id')
    cate_name = data.get('cate_name', '').strip()
    cate_alias = data.get('cate_alias', '').strip()

    if not cate_id:
        return fail('分类ID不能为空')

    category = db.session.get(Category, cate_id)
    if not category:
        return fail('分类不存在')

    existing = Category.query.filter(
        Category.cate_name == cate_name,
        Category.id != cate_id
    ).first()
    if existing:
        return fail('分类名称已存在')

    if cate_name:
        category.cate_name = cate_name
    if cate_alias:
        category.cate_alias = cate_alias

    db.session.commit()
    return success(message='更新分类成功')


@category_bp.route('/my/cate/del', methods=['DELETE'])
@login_required
def delete_cate():
    cate_id = request.args.get('id', type=int)
    if not cate_id:
        return fail('分类ID不能为空')

    category = db.session.get(Category, cate_id)
    if not category:
        return fail('分类不存在')

    db.session.delete(category)
    db.session.commit()
    return success(message='删除分类成功')
