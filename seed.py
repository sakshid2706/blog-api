from app import create_app, db
from app.model import User, Post 

app = create_app()

with app.app_context():
    print("Clearing old data...")

    # 🔥 Delete child first
    # Post.query.delete()
    # User.query.delete()
    # db.session.commit()
    print("Database URL:", db.engine.url)

    db.drop_all()
    db.create_all()

    print("Tables after create_all:", db.inspect(db.engine).get_table_names())

    print("Adding users...")


    users_data = [
        ("sakshi", "sakshi@email.com", "pass123", "admin"),
        ("rahul", "rahul@email.com", "pass123" , "user"),
        ("anita", "anita@email.com", "pass123", "user"),
        ("jasmine", "jasmine@email.com", "pass123", "user"),
        ("ram", "ram@email.com", "pass123", "user"),
        ("harshit", "harshit@email.com", "pass123", "user"),
    ]

    users = []

    for username, email, password, role in users_data:
        user = User(username=username, email=email, role=role)
        user.set_password(password)
        users.append(user)

    db.session.add_all(users)
    db.session.commit()

    print("Users added successfully!")

    # Now users have IDs assigned
    user1 = users[0]
    user2 = users[1]
    user3 = users[2]
    user4 = users[3]
    user5 = users[4]
    user6 = users[5]

    print("Adding posts...")

    posts_data = [
        {
            "title": "My First Blog",
            "content": "This is my first blog post!",
            "author": user1
        },
        {
            "title": "Flask is Fun",
            "content": "Learning Flask step by step.",
            "author": user1
        },
        {
            "title": "Backend Journey",
            "content": "Understanding models and relationships.",
            "author": user2
        },
        {
            "title": "My Journey",
            "content": "This is completely new.",
            "author": user3
        },
        {
            "title": "Email new contents",
            "content": "My contents",
            "author": user4
        },
        {
            "title": "When you read",
            "content": "GoodReads give you good recommendations",
            "author": user5
        },
        {
            "title": "Narnia",
            "content": "This movie has 3 parts.",
            "author": user6
        }
    ]

    posts = [Post(**data) for data in posts_data]

    db.session.add_all(posts)
    db.session.commit()

    print("Manual seed completed successfully!")