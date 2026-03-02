from flask import Blueprint, jsonify, request
from app.model import User, Post
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token, get_jwt

bp = Blueprint("api", __name__)

@bp.route("/users")
def get_users():
    users = User.query.all()
    result = []

    for user in users:
        result.append({
            "id": user.id,
            "username": user.username,
            "email": user.email
        })

    return jsonify(result)


# @bp.route("/posts")
# def get_posts():
#     posts = Post.query.all()
#     result = []

#     for post in posts:
#         result.append({
#             "id": post.id,
#             "title": post.title,
#             "content": post.content,
#             "author": post.author.username
#         })

#     return jsonify(result)


@bp.route("/posts", methods=["GET"])
def get_all_posts():

    limit = request.args.get("limit", type=int)
    offset = request.args.get("offset", default=0, type=int)

    query = Post.query.order_by(Post.id.desc())  # latest first

    # Apply pagination only if limit is provided
    MAX_LIMIT = 50
    
    if limit:
        limit = min(limit, MAX_LIMIT)
        query = query.offset(offset).limit(limit)

    posts = query.all()

    return {
        "count": len(posts),
        "posts": [
            {
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "user_id": post.user_id
            }
            for post in posts
        ]
    }, 200

@bp.route("/myposts", methods=["GET"])
@jwt_required()
def get_my_posts():
    current_user_id = get_jwt_identity()

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)

    posts = Post.query.filter_by(user_id=current_user_id) \
                      .paginate(page=page, per_page=per_page, error_out=False)

    return {
        "posts": [
            {
                "id": post.id,
                "title": post.title,
                "content": post.content
            }
            for post in posts.items
        ],
        "total_posts": posts.total,
        "total_pages": posts.pages,
        "current_page": posts.page
    }, 200

@bp.route("/users/<int:id>")
def get_user(id):
    user = User.query.get_or_404(id)

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email
    }


# @bp.route("/posts", methods=["POST"])
# def create_post():
#     data = request.get_json()

#     # Get user from JWT token
#     user_id = get_jwt_identity()

#     # Basic validation
#     if not data or not data.get("title") or not data.get("content") or not data.get("user_id"):
#         return {"error": "Missing required fields"}, 400

#     # Check if user exists
#     user = User.query.get(data["user_id"])
#     if not user:
#         return {"error": "User not found"}, 404

#     new_post = Post(
#         title=data["title"],
#         content=data["content"],
#         user_id=data["user_id"]
#     )

#     db.session.add(new_post)
#     db.session.commit()

#     return {
#         "message": "Post created successfully",
#         "post_id": new_post.id
#     }, 201

#new version makes sure that the person can't hack and provide the faked userid and write a post for that person, 
#the works only on token provided
@bp.route("/posts", methods=["POST"])
@jwt_required()
def create_post():
    data = request.get_json()

    user_id = int(get_jwt_identity())

    if not data or not data.get("title") or not data.get("content"):
        return {"error": "Missing required fields"}, 400

    new_post = Post(
        title=data["title"],
        content=data["content"],
        user_id=user_id   # 🔥 take from token, not request
    )

    db.session.add(new_post)
    db.session.commit()

    return {
        "message": "Post created successfully",
        "post_id": new_post.id
    }, 201

# @bp.route("/users", methods=["POST"])
# def create_user():
#     data = request.get_json()

#     # Basic validation
#     if not data or not data.get("username") or not data.get("email"):
#         return {"error": "Missing required fields"}, 400

#     new_user = User(
#         username=data["username"],
#         email=data["email"]
#     )

#     db.session.add(new_user)
#     db.session.commit()

#     return {
#         "message": "User created successfully",
#         "user_id": new_user.id
#     }, 201


@bp.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("email"):
        return {"error": "Missing required fields"}, 400

    # 🔥 Check duplicate email
    existing_user = User.query.filter_by(email=data["email"]).first()
    if existing_user:
        return {"error": "Email already exists"}, 400

    new_user = User(
        username=data["username"],
        email=data["email"]
    )

    db.session.add(new_user)
    db.session.commit()

    return {
        "message": "User created successfully",
        "user_id": new_user.id
    }, 201

@bp.route("/users/<int:id>", methods=["PUT"])
def update_user(id):
    user = User.query.get_or_404(id)
    data = request.get_json()

    if "username" in data:
        user.username = data["username"]

    if "email" in data:
        user.email = data["email"]

    db.session.commit()

    return {"message": "User updated successfully"}

@bp.route("/users/<int:id>", methods=["DELETE"])
def delete_user(id):
    user = User.query.get_or_404(id)

    db.session.delete(user)
    db.session.commit()

    return {"message": "User deleted successfully"}

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "User already exists"}), 400

    user = User(
        username=data['username'],
        email=data['email']
    )
    user.set_password(data['password'])

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered"}), 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    user = User.query.filter_by(email=data['email']).first()

    if not user or not user.check_password(data['password']):
        return jsonify({"message": "Invalid credentials"}), 401

    # access_token = create_access_token(identity=str(user.id))
    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role}
    )

    return jsonify({
        "access_token": access_token,
        "user": {
            "id": user.id,
            "role": user.role
        }
    })

from flask_jwt_extended import jwt_required, get_jwt_identity

@bp.route("/profile")
@jwt_required()
def profile():
    user_id = int(get_jwt_identity())
    return {"message": f"Logged in user id is {user_id}"}
# @bp.route('/login', methods=['POST'])
# def login():
#     data = request.get_json()

#     if not data or not data.get('email') or not data.get('password'):
#         return jsonify({"message": "Email and password required"}), 400

#     user = User.query.filter_by(email=data['email']).first()

#     if not user or not user.check_password(data['password']):
#         return jsonify({"message": "Invalid credentials"}), 401

#     access_token = create_access_token(identity=user.id)

#     return jsonify({
#         "access_token": access_token,
#         "user": {
#             "id": user.id,
#             "role": user.role
#         }
#     }), 200
# @bp.route('/login', methods=['POST'])
# def login():
#     data = request.get_json()
#     print("DATA:", data)

#     if not data:
#         return {"error": "No JSON received"}, 400

#     user = User.query.filter_by(email=data.get('email')).first()
#     print("USER:", user)

#     if not user:
#         return {"error": "User not found"}, 404

#     print("CHECKING PASSWORD")

#     if not user.check_password(data.get('password')):
#         return {"error": "Wrong password"}, 401

#     print("CREATING TOKEN")

#     token = create_access_token(identity=user.id)

#     print("TOKEN CREATED")

#     return {"access_token": token}, 200

# @bp.route('/posts', methods=['POST'])
# @jwt_required()
# def create_post():
#     user_id = get_jwt_identity()
#     return jsonify({"message": f"Post created by user {user_id}"})


@bp.route("/admin-only")
@jwt_required()
def admin_only():
    claims = get_jwt()
    
    if claims.get("role") != "admin":
        return {"error": "Admins only"}, 403

    return {"message": "Welcome Admin 🔥"}

@bp.route("/posts/<int:post_id>", methods=["DELETE"])
@jwt_required()
def delete_post(post_id):
    user_id = int(get_jwt_identity())
    
    post = Post.query.get_or_404(post_id)

    # 🔥 OWNER CHECK
    if post.user_id != user_id:
        return {"message": "You are not allowed to delete this post"}, 403

    db.session.delete(post)
    db.session.commit()

    return {"message": "Post deleted successfully"}

