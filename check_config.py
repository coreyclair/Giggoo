from app import create_app

app = create_app('development')
print(app.config["SQLALCHEMY_DATABASE_URI"])