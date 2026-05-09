from flask import jsonify


def success(data=None, message='操作成功', **extra):
    body = {
        'code': 0,
        'message': message,
        'data': data if data is not None else {},
    }
    body.update(extra)
    return jsonify(body)


def fail(message='操作失败', code=1, data=None):
    return jsonify({
        'code': code,
        'message': message,
        'data': data or {}
    })
