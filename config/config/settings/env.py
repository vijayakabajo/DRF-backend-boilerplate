import environ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env(
    DEBUG=(bool, False),
)

# Load base env
environ.Env.read_env(BASE_DIR / ".env")

ENV_TYPE = env("ENV_TYPE", default="local")

if ENV_TYPE == "local":
    environ.Env.read_env(BASE_DIR / "secrets/.env.local.secrets")
elif ENV_TYPE == "preproduction":
    environ.Env.read_env(BASE_DIR / "secrets/.env.preproduction.secrets")
elif ENV_TYPE == "production":
    environ.Env.read_env(BASE_DIR / "secrets/.env.production.secrets")
else:
    raise Exception(f"Unknown ENV_TYPE: {ENV_TYPE}")
