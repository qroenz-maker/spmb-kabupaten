import os

APP_ENV = os.getenv("APP_ENV", "demo")

IS_DEMO = APP_ENV == "demo"
IS_PRODUCTION = APP_ENV == "production"
