# settings.py - configuração do ambiente de homologação

DEBUG = False
ALLOWED_HOSTS = ["hml.minhaempresa.com"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "hml_db",
        "USER": "app_user",
        "PASSWORD": "Hml#2024_Secret",
        "HOST": "10.0.9.31",
        "PORT": 5432,
    }
}

SECRET_KEY = "django-insecure-k3n!2x9_trocar_depois_0987"
