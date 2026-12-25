from app import create_app
#checking create app config
app = create_app('development')
print(app.config["SQLALCHEMY_DATABASE_URI"])