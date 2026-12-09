import runpy

module = runpy.run_path("TIFC2DEV-PY-BC-07_Protecting_Routes_Instructor.py")

app = module["app"]
db = module["db"]
User = module["User"]
Post = module["Post"]
generate_password_hash = module["generate_password_hash"]


with app.app_context():
    maya = User.query.filter_by(username="maya").first()
    alex = User.query.filter_by(username="alex").first()

    if not maya:
        maya = User(
            username="maya",
            password_hash=generate_password_hash("maya123"),
        )
        db.session.add(maya)

    if not alex:
        alex = User(
            username="alex",
            password_hash=generate_password_hash("alex123"),
        )
        db.session.add(alex)

    db.session.commit()

    # Reset the posts so each demo starts with one post for Maya and one for Alex.
    Post.query.delete()
    db.session.commit()

    if Post.query.count() == 0:
        db.session.add_all([
            Post(
                content="Maya's post",
                likes=5,
                user_id=maya.id,
            ),
            Post(
                content="Alex's post",
                likes=3,
                user_id=alex.id,
            ),
        ])
        db.session.commit()

    print("Seed data created.")
    print()

    print("Test accounts:")
    print("  Maya: maya / maya123")
    print("  Alex: alex / alex123")
    print()

    print("Users:")
    print([(u.id, u.username) for u in User.query.all()])

    print()
    print("Posts:")
    print([(p.id, p.content, p.user_id) for p in Post.query.all()])