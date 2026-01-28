class Config:
    SECRET_KEY = "change-this-secret-key"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:password@localhost/noteflair"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
