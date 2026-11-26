import os
from Epyc.settings import *  # noqa
DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql",
    "NAME": "postgres", "USER": os.environ["PGU"], "PASSWORD": os.environ.get("PGP", ""),
    "HOST": os.environ["PGH"], "PORT": os.environ["PGPORT_T"]}}
