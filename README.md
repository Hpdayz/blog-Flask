# BigEvent Flask Backend

大事件管理系统后端服务，基于 Flask + MySQL 开发，为 Vue3 前端提供 RESTful API。

## 技术栈

| 层面 | 技术 |
|------|------|
| Web 框架 | Flask 3.1 |
| ORM | SQLAlchemy 2.0 + Flask-SQLAlchemy |
| 数据库 | MySQL 8.0 |
| 认证 | JWT (PyJWT) |
| 密码加密 | Werkzeug Security |
| 跨域 | Flask-CORS |
| 数据库驱动 | PyMySQL |

## 项目结构

```
BigEvent_Flask/
├── app/
│   ├── __init__.py          # 应用工厂，蓝图注册，自动建表
│   ├── config.py             # 配置类
│   ├── models/
│   │   ├── __init__.py       # 模型汇总
│   │   ├── user.py           # 用户模型
│   │   ├── category.py       # 文章分类模型
│   │   └── article.py        # 文章模型
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── user.py           # 注册/登录/用户/密码/头像
│   │   ├── category.py       # 分类 CRUD
│   │   └── article.py        # 文章 CRUD + 图片上传
│   └── utils/
│       ├── __init__.py
│       ├── response.py       # 统一响应格式
│       └── auth.py           # JWT 生成/验证/装饰器
├── uploads/                   # 上传文件目录
├── .env                       # 环境变量
├── requirements.txt           # Python 依赖
├── run.py                     # 启动入口
├── API.md                     # 接口文档
└── README.md
```

## 快速开始

### 1. 环境要求

- Python 3.12+
- MySQL 8.0 (已安装并运行)
- conda (推荐)

### 2. 创建数据库

```sql
CREATE DATABASE IF NOT EXISTS bigevent
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

### 3. 安装依赖

```bash
conda activate study
pip install -r requirements.txt
```

### 4. 配置环境变量

编辑 `.env` 文件：

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key
DATABASE_URL=mysql+pymysql://root:123@localhost:3306/bigevent
JWT_EXPIRATION_HOURS=24
```

### 5. 启动

```bash
python run.py
```

服务启动后访问 `http://localhost:5000`，数据库表自动创建，无需手动迁移。

### 6. 与前端联调

将前端 `src/utils/request.js` 中的 `baseURL` 指向本服务：

```js
const baseURL = 'http://localhost:5000'
```

## 配置说明

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| SECRET_KEY | bigevent-secret-key | JWT 签名密钥 |
| DATABASE_URL | mysql+pymysql://root:123@localhost:3306/bigevent | 数据库连接 |
| JWT_EXPIRATION_HOURS | 24 | Token 有效期（小时） |
| MAX_CONTENT_LENGTH | 16MB | 上传文件大小限制 |

## API 接口

完整接口文档见 [API.md](./API.md)

| 模块 | 接口数 | 说明 |
|------|--------|------|
| 用户 | 6 | 注册、登录、信息、密码、头像 |
| 分类 | 4 | 增删改查 |
| 文章 | 5 | 增删改查 + 分页筛选 |
| 静态 | 1 | 上传文件访问 |
