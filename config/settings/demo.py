import os

from django.core.management.utils import get_random_secret_key

# La copia de demostracion trabaja siempre con una SQLite propia.
os.environ["OFFLINE_MODE"] = "True"
os.environ["DATABASE_URL"] = ""
os.environ["LICENSE_REQUIRED"] = "False"
os.environ["USE_S3"] = "False"
os.environ.setdefault("SECRET_KEY", get_random_secret_key())
render_host = os.getenv("RENDER_EXTERNAL_HOSTNAME", "").strip()
existing_hosts = [h.strip() for h in os.getenv("ALLOWED_HOSTS", "").split(",") if h.strip()]
demo_hosts = existing_hosts or ["*"]
for host in ("localhost", "127.0.0.1", render_host, ".onrender.com"):
    if host and host not in demo_hosts:
        demo_hosts.append(host)
os.environ["ALLOWED_HOSTS"] = ",".join(demo_hosts)

from .prod import *  # noqa: E402,F401,F403
from .prod import BASE_DIR, LOCAL_DATABASE  # noqa: E402

DATABASES = {"default": {**LOCAL_DATABASE, "NAME": BASE_DIR / "db.sqlite3"}}
DATABASE_ROUTERS = []
ROOT_URLCONF = "config.demo_urls"
PASSWORD_RESET_PUBLIC_ORIGIN = f"https://{render_host}" if render_host else ""
_csrf_origins = [
    o.strip() for o in os.getenv("CSRF_TRUSTED_ORIGINS", "").split(",") if o.strip()
]
for origin in (
    PASSWORD_RESET_PUBLIC_ORIGIN,
    "https://*.onrender.com",
    "https://*.up.railway.app",
    "https://*.fly.dev",
    "https://*.koyeb.app",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
):
    if origin and origin not in _csrf_origins:
        _csrf_origins.append(origin)
CSRF_TRUSTED_ORIGINS = _csrf_origins
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = bool(render_host)
SECURE_REDIRECT_EXEMPT = [r"^demo-version/$"]
SESSION_COOKIE_SECURE = bool(render_host)
CSRF_COOKIE_SECURE = bool(render_host)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
SERVIR_MEDIA_LOCAL = True
PROFILE_PHOTOS_IN_DATABASE = True
