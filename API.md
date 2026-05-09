# BigEvent 后端 API 文档

## 基础说明

- **Base URL**: `http://localhost:5000`
- **Content-Type**: `application/json`（文件上传接口除外）
- **认证方式**: 登录后获取 token，后续请求在 `Authorization` 请求头中携带

## 统一响应格式

### 成功响应

```json
{
  "code": 0,
  "message": "操作成功",
  "data": {},
  "total": 10      // 仅分页接口返回此字段
}
```

### 失败响应

```json
{
  "code": 1,
  "message": "错误描述",
  "data": {}
}
```

> **注意**: HTTP 状态码 401 时前端会自动跳转至登录页。

---

## 一、用户模块

### 1.1 用户注册

| 项目 | 内容 |
|------|------|
| **路径** | `POST /api/reg` |
| **认证** | 否 |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| username | string | 是 | 用户名，5-10 位字符 |
| password | string | 是 | 密码，6-15 位非空字符 |

**请求示例**

```json
{
  "username": "testuser",
  "password": "123456"
}
```

**成功响应**

```json
{
  "code": 0,
  "message": "注册成功",
  "data": {}
}
```

**常见错误**

| message | 原因 |
|---------|------|
| 用户名和密码不能为空 | 未传 username 或 password |
| 用户名必须是5-10位的字符 | 用户名长度不符合 |
| 密码必须是6-15位的非空字符 | 密码长度不符合 |
| 用户名已存在 | 用户名重复 |

---

### 1.2 用户登录

| 项目 | 内容 |
|------|------|
| **路径** | `POST /api/login` |
| **认证** | 否 |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |

**请求示例**

```json
{
  "username": "testuser",
  "password": "123456"
}
```

**成功响应**

```json
{
  "code": 0,
  "message": "登录成功",
  "data": {},
  "token": "eyJhbGciOiJIUzI1NiIs..."
}
```

> token 在响应的顶层，后续请求需放入 `Authorization` 请求头。

---

### 1.3 获取用户信息

| 项目 | 内容 |
|------|------|
| **路径** | `GET /my/userinfo` |
| **认证** | 是 |

**成功响应**

```json
{
  "code": 0,
  "message": "操作成功",
  "data": {
    "id": 1,
    "username": "testuser",
    "nickname": "testuser",
    "email": "user@example.com",
    "user_pic": "http://localhost:5000/uploads/abc123.png"
  }
}
```

---

### 1.4 更新用户信息

| 项目 | 内容 |
|------|------|
| **路径** | `PUT /my/userinfo` |
| **认证** | 是 |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| nickname | string | 否 | 用户昵称 |
| email | string | 否 | 邮箱地址 |

```json
{
  "nickname": "新昵称",
  "email": "new@example.com"
}
```

---

### 1.5 修改密码

| 项目 | 内容 |
|------|------|
| **路径** | `PATCH /my/update` |
| **认证** | 是 |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| old_pwd | string | 是 | 原密码 |
| new_pwd | string | 是 | 新密码，6-15 位非空字符 |
| re_pwd | string | 是 | 确认新密码 |

```json
{
  "old_pwd": "123456",
  "new_pwd": "654321",
  "re_pwd": "654321"
}
```

**常见错误**

| message | 原因 |
|---------|------|
| 原密码错误 | old_pwd 不正确 |
| 两次输入密码不一致 | new_pwd 与 re_pwd 不匹配 |

---

### 1.6 更新头像

| 项目 | 内容 |
|------|------|
| **路径** | `PATCH /my/update/avatar` |
| **认证** | 是 |
| **Content-Type** | `application/json` 或 `multipart/form-data` |

**方式一：Base64 JSON**（前端默认）

```json
{
  "avatar": "data:image/png;base64,iVBORw0KGgo..."
}
```

**方式二：文件上传**

```
Content-Type: multipart/form-data
avatar: [图片文件]
```

**成功响应**

```json
{
  "code": 0,
  "message": "头像更新成功",
  "data": {
    "user_pic": "http://localhost:5000/uploads/def456.png"
  }
}
```

---

## 二、文章分类模块

> 以下接口均需认证。

### 2.1 获取分类列表

| 项目 | 内容 |
|------|------|
| **路径** | `GET /my/cate/list` |

**成功响应**

```json
{
  "code": 0,
  "message": "操作成功",
  "data": [
    {
      "id": 1,
      "cate_name": "技术",
      "cate_alias": "tech"
    }
  ]
}
```

---

### 2.2 添加分类

| 项目 | 内容 |
|------|------|
| **路径** | `POST /my/cate/add` |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| cate_name | string | 是 | 分类名称，1-10 位 |
| cate_alias | string | 是 | 分类别名，1-15 位字母数字 |

```json
{
  "cate_name": "技术文章",
  "cate_alias": "tech"
}
```

---

### 2.3 编辑分类

| 项目 | 内容 |
|------|------|
| **路径** | `PUT /my/cate/info` |

**请求参数** (JSON)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | int | 是 | 分类 ID |
| cate_name | string | 否 | 新分类名称 |
| cate_alias | string | 否 | 新分类别名 |

```json
{
  "id": 1,
  "cate_name": "科技文章",
  "cate_alias": "tech_new"
}
```

---

### 2.4 删除分类

| 项目 | 内容 |
|------|------|
| **路径** | `DELETE /my/cate/del` |

**请求参数** (Query)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | int | 是 | 分类 ID |

**示例**: `DELETE /my/cate/del?id=1`

---

## 三、文章管理模块

> 以下接口均需认证。

### 3.1 文章列表（分页+筛选）

| 项目 | 内容 |
|------|------|
| **路径** | `GET /my/article/list` |

**请求参数** (Query)

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| pagenum | int | 1 | 当前页码 |
| pagesize | int | 2 | 每页条数 |
| cate_id | string | "" | 按分类筛选（空则不筛选） |
| state | string | "" | 按状态筛选（"已发布"/"草稿"） |

**示例**: `GET /my/article/list?pagenum=1&pagesize=5&cate_id=2&state=已发布`

**成功响应**

```json
{
  "code": 0,
  "message": "操作成功",
  "data": [
    {
      "id": 1,
      "title": "文章标题",
      "content": "<p>正文内容</p>",
      "cover_img": "/uploads/xxx.png",
      "state": "已发布",
      "cate_id": 2,
      "cate_name": "技术",
      "author_id": 1,
      "pub_date": "2026-05-07 13:36:03"
    }
  ],
  "total": 100
}
```

> data 直接为文章数组，total 在同一层级。

---

### 3.2 添加文章

| 项目 | 内容 |
|------|------|
| **路径** | `POST /my/article/add` |
| **Content-Type** | `multipart/form-data` |

**请求参数** (FormData)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| title | string | 是 | 文章标题 |
| content | string | 否 | 文章正文（HTML） |
| cate_id | int | 是 | 分类 ID |
| cover_img | file/string | 否 | 封面图片（文件或路径） |
| state | string | 否 | 状态：`"已发布"` / `"草稿"`，默认草稿 |

---

### 3.3 获取文章详情

| 项目 | 内容 |
|------|------|
| **路径** | `GET /my/article/info` |

**请求参数** (Query)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | int | 是 | 文章 ID |

**示例**: `GET /my/article/info?id=1`

---

### 3.4 编辑文章

| 项目 | 内容 |
|------|------|
| **路径** | `PUT /my/article/info` |
| **Content-Type** | `multipart/form-data` |

**请求参数** (FormData)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | int | 是 | 文章 ID |
| title | string | 否 | 新标题 |
| content | string | 否 | 新正文 |
| cate_id | int | 否 | 新分类 ID |
| cover_img | file/string | 否 | 新封面 |
| state | string | 否 | 新状态 |

---

### 3.5 删除文章

| 项目 | 内容 |
|------|------|
| **路径** | `DELETE /my/article/info` |

**请求参数** (Query)

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | int | 是 | 文章 ID |

**示例**: `DELETE /my/article/info?id=1`

---

## 四、静态文件

### 4.1 访问上传文件

| 项目 | 内容 |
|------|------|
| **路径** | `GET /uploads/<filename>` |
| **认证** | 否 |

**示例**: `GET http://localhost:5000/uploads/abc123.png`

---

## 五、认证说明

1. 调用 `/api/login` 获取 token
2. 后续请求将 token 放入 `Authorization` 请求头
3. token 有效期 24 小时（可在 `.env` 中配置）
4. token 过期或无效时返回 HTTP 401

```
Authorization: eyJhbGciOiJIUzI1NiIs...
```
