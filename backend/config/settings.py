# SPDX-License-Identifier: AGPL-3.0-only
import os
from pathlib import Path
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from apps.core.policy import load_policy

BASE_DIR = Path(__file__).resolve().parent.parent
# Docker injects .env; direct management commands read the same project file.
_runtime_environment = os.environ.get('FUZZY_PANCAKE_ENVIRONMENT', os.environ.get('CXTRA_ENVIRONMENT'))
_env_path = Path(os.environ.get('FUZZY_PANCAKE_ENV_FILE') or os.environ.get('CXTRA_ENV_FILE', str(BASE_DIR.parent / '.env')))
if _env_path.exists():
    for _line in _env_path.read_text(encoding='utf-8').splitlines():
        _line = _line.strip()
        if _line and not _line.startswith('#') and '=' in _line:
            _key, _value = _line.split('=', 1)
            os.environ.setdefault(_key.strip(), _value.strip())
POLICY = load_policy()
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
if not SECRET_KEY or SECRET_KEY == "__GENERATE__":
    raise ImproperlyConfigured("Set DJANGO_SECRET_KEY; run devctl init first")
DEBUG = os.environ.get("DJANGO_DEBUG", "false").lower() == "true"
ALLOWED_HOSTS = os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,api").split(",")
CSRF_TRUSTED_ORIGINS = [x for x in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if x]
INSTALLED_APPS = ["django.contrib.auth", "django.contrib.contenttypes", "django.contrib.sessions",
                  "django.contrib.staticfiles", "graphene_django", "apps.core", "apps.legal", "apps.fuzcake", "apps.accounts", "apps.stores", "apps.catalog", "apps.commerce", "apps.activity", "apps.conversations", "apps.moderation", "apps.buying_requests", "apps.grading", "apps.reporting", "apps.auctions", "apps.warehouse", "apps.notifications.apps.NotificationsConfig"]
MIDDLEWARE = ["apps.core.middleware.RequestIdMiddleware", "apps.core.access.TunnelAccessMiddleware",
              "django.middleware.security.SecurityMiddleware",
              "whitenoise.middleware.WhiteNoiseMiddleware",
              "django.contrib.sessions.middleware.SessionMiddleware", "django.middleware.common.CommonMiddleware",
              "django.middleware.csrf.CsrfViewMiddleware", "django.contrib.auth.middleware.AuthenticationMiddleware"]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "APP_DIRS": True,
              "OPTIONS": {"context_processors": ["django.template.context_processors.request"]}}]
WSGI_APPLICATION = "config.wsgi.application"
if os.environ.get("DJANGO_TEST_SQLITE") == "1":
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "test.sqlite3"}}
else:
    DATABASES = {"default": dj_database_url.config(default="postgresql://cxtra:invalid@db:18473/cxtra", conn_max_age=60)}
AUTH_USER_MODEL = "accounts.User"
import uuid
_namespace = os.environ.get('ACTIVITY_ACCOUNT_NAMESPACE', '')
if os.environ.get('DJANGO_TEST_SQLITE') == '1' and _namespace in ('', '__GENERATE__'):
    _namespace = '00000000-0000-4000-8000-000000000001'
try:
    ACTIVITY_ACCOUNT_NAMESPACE = uuid.UUID(_namespace)
    ACTIVITY_SQLITE_BUSY_TIMEOUT_MS = int(os.environ.get('ACTIVITY_SQLITE_BUSY_TIMEOUT_MS', '2000'))
    if not 100 <= ACTIVITY_SQLITE_BUSY_TIMEOUT_MS <= 5000:
        raise ValueError('Invalid timeout')
except ValueError as error:
    raise ImproperlyConfigured('Initialize ACTIVITY_ACCOUNT_NAMESPACE with devctl init and set a valid activity timeout.') from error
ACTIVITY_SQLITE_PATH = Path(os.environ.get('ACTIVITY_SQLITE_PATH') or BASE_DIR / '.activity' / 'activity.sqlite3')
DATABASES['activity'] = {
    'ENGINE': 'django.db.backends.sqlite3', 'NAME': ACTIVITY_SQLITE_PATH,
    'OPTIONS': {'timeout': ACTIVITY_SQLITE_BUSY_TIMEOUT_MS / 1000, 'transaction_mode': 'IMMEDIATE'},
}
DATABASE_ROUTERS = ['apps.activity.router.ActivityRouter']
AUTHENTICATION_BACKENDS = ["apps.accounts.backends.LocalAwareBackend"]
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "apps.accounts.validators.PolicyPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
GRAPHENE = {"SCHEMA": "apps.core.schema.schema", "MIDDLEWARE": []}
LANGUAGE_CODE = os.environ.get("LANGUAGE_CODE", "en-us")
TIME_ZONE = os.environ.get("TIME_ZONE", "UTC")
USE_I18N = True
USE_TZ = True
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {"default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
            "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"}}
MEDIA_ROOT = Path(os.environ.get("MEDIA_STORAGE_ROOT") or BASE_DIR / "media")
if not MEDIA_ROOT.is_absolute():
    raise ImproperlyConfigured("MEDIA_STORAGE_ROOT must be an absolute path")
SESSION_ENGINE = "django.contrib.sessions.backends.db"
SESSION_COOKIE_AGE = POLICY["auth"]["session_seconds"]
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "true").lower() == "true"
CSRF_COOKIE_SECURE = SESSION_COOKIE_SECURE
DATA_UPLOAD_MAX_MEMORY_SIZE = int(os.environ.get("DATA_UPLOAD_MAX_MEMORY_SIZE", "2097152"))
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = os.environ.get("EMAIL_HOST", "mailpit")
EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "18475"))
EMAIL_TIMEOUT = int(os.environ.get("EMAIL_TIMEOUT", "10"))
EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "")
for _email_flag in ('EMAIL_USE_TLS', 'EMAIL_USE_SSL'):
    if os.environ.get(_email_flag, 'false').lower() not in ('true', 'false'):
        raise ImproperlyConfigured(f'{_email_flag} must be true or false')
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'false').lower() == 'true'
EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL', 'false').lower() == 'true'
if EMAIL_USE_TLS and EMAIL_USE_SSL:
    raise ImproperlyConfigured('Choose SMTP STARTTLS or implicit TLS, not both')
DEFAULT_FROM_EMAIL = os.environ.get("DEFAULT_FROM_EMAIL", "noreply@cxtra.local")
CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", "redis://cache:18474/2")
CELERY_RESULT_BACKEND = None
CELERY_TASK_DEFAULT_QUEUE = "cxtra"
CELERY_TASK_IGNORE_RESULT = True
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
SALEOR_API_URL = os.environ.get("SALEOR_API_URL", "http://saleor:18472/graphql/")
SALEOR_APP_TOKEN = os.environ.get("SALEOR_APP_TOKEN", "")

# Identity service runtime configuration; deployment values live in .env.template.
AUTH_TOKEN_SECONDS = int(os.environ.get("AUTH_TOKEN_SECONDS", "1800"))
AUTH_TOKEN_BYTES = int(os.environ.get("AUTH_TOKEN_BYTES", "32"))
AUTH_RATE_LIMIT = int(os.environ.get("AUTH_RATE_LIMIT", "10"))
AUTH_RATE_WINDOW = int(os.environ.get("AUTH_RATE_WINDOW", "900"))
GOOGLE_OAUTH_CLIENT_ID = os.environ.get("GOOGLE_OAUTH_CLIENT_ID", "")
GOOGLE_OAUTH_CLIENT_SECRET = os.environ.get("GOOGLE_OAUTH_CLIENT_SECRET", "")
GOOGLE_OAUTH_REDIRECT_URI = os.environ.get("GOOGLE_OAUTH_REDIRECT_URI", "")
FACEBOOK_OAUTH_CLIENT_ID = os.environ.get("FACEBOOK_OAUTH_CLIENT_ID", "")
FACEBOOK_OAUTH_CLIENT_SECRET = os.environ.get("FACEBOOK_OAUTH_CLIENT_SECRET", "")
FACEBOOK_OAUTH_REDIRECT_URI = os.environ.get("FACEBOOK_OAUTH_REDIRECT_URI", "")
FACEBOOK_GRAPH_API_VERSION = os.environ.get("FACEBOOK_GRAPH_API_VERSION", "v27.0")
PROFILE_TEXT_MAX_LENGTH = int(os.environ.get("PROFILE_TEXT_MAX_LENGTH", "2000"))
if min(AUTH_TOKEN_SECONDS, AUTH_RATE_LIMIT, AUTH_RATE_WINDOW, PROFILE_TEXT_MAX_LENGTH) <= 0 or AUTH_TOKEN_BYTES < 32:
    raise ImproperlyConfigured("Identity limits must be positive and tokens need at least 32 random bytes")

SALEOR_CHANNEL = os.environ.get('SALEOR_CHANNEL', 'cxtra-demo-vnd')
SALEOR_TIMEOUT_SECONDS = int(os.environ.get('SALEOR_TIMEOUT_SECONDS', '10'))
SALEOR_RESPONSE_MAX_BYTES = int(os.environ.get('SALEOR_RESPONSE_MAX_BYTES', '2097152'))
CATALOG_SEARCH_MAX_LENGTH = int(os.environ.get('CATALOG_SEARCH_MAX_LENGTH', '200'))
CATALOG_SEARCH_PRICE_DIGITS = int(os.environ.get('CATALOG_SEARCH_PRICE_DIGITS', '18'))
CATALOG_SEARCH_PRICE_DECIMALS = int(os.environ.get('CATALOG_SEARCH_PRICE_DECIMALS', '6'))
if not 1 <= CATALOG_SEARCH_PRICE_DIGITS <= 24 or not 0 <= CATALOG_SEARCH_PRICE_DECIMALS < CATALOG_SEARCH_PRICE_DIGITS or CATALOG_SEARCH_PRICE_DECIMALS > 6:
    raise ImproperlyConfigured('Catalog price search requires 1..24 digits and 0..6 decimal places, fewer than the total digits.')

if min(SALEOR_TIMEOUT_SECONDS, SALEOR_RESPONSE_MAX_BYTES, CATALOG_SEARCH_MAX_LENGTH, EMAIL_TIMEOUT) <= 0:
    raise ImproperlyConfigured('Network limits must be positive')

CSRF_FAILURE_VIEW = 'apps.core.views.csrf_failure'
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'filters': {'request_id': {'()': 'apps.core.middleware.RequestIdFilter'}},
    'formatters': {'request': {'format': '%(levelname)s request_id=%(request_id)s %(name)s %(message)s'}},
    'handlers': {'console': {'class': 'logging.StreamHandler', 'filters': ['request_id'], 'formatter': 'request'}},
    'root': {'handlers': ['console'], 'level': os.environ.get('LOG_LEVEL', 'INFO')},
}

DEMO_IMAGE_MODE = os.environ.get('DEMO_IMAGE_MODE', 'PACKAGED_FIRST')
if DEMO_IMAGE_MODE not in ('PACKAGED_FIRST', 'NETWORK_ONLY'):
    raise ImproperlyConfigured('DEMO_IMAGE_MODE must be PACKAGED_FIRST or NETWORK_ONLY')
DEMO_IMAGE_MAX_BYTES = int(os.environ.get('DEMO_IMAGE_MAX_BYTES', '5242880'))
DEMO_IMAGE_USER_AGENT = os.environ.get('DEMO_IMAGE_USER_AGENT', 'CXTRA-Demo-Seeder/1.0')
DEMO_IMAGE_TIMEOUT_SECONDS = int(os.environ.get('DEMO_IMAGE_TIMEOUT_SECONDS', '30'))
DEMO_IMAGE_ATTEMPTS = int(os.environ.get('DEMO_IMAGE_ATTEMPTS', '3'))
DEMO_IMAGE_RETRY_BASE_SECONDS = int(os.environ.get('DEMO_IMAGE_RETRY_BASE_SECONDS', '2'))
DEMO_IMAGE_RETRY_MAX_WAIT_SECONDS = int(os.environ.get('DEMO_IMAGE_RETRY_MAX_WAIT_SECONDS', '30'))
DEMO_IMAGE_CACHE_DIR = os.environ.get('DEMO_IMAGE_CACHE_DIR') or str(MEDIA_ROOT / '.demo-image-cache')
if not (1 <= DEMO_IMAGE_TIMEOUT_SECONDS <= 120 and 1 <= DEMO_IMAGE_ATTEMPTS <= 5
        and 1 <= DEMO_IMAGE_RETRY_BASE_SECONDS <= DEMO_IMAGE_RETRY_MAX_WAIT_SECONDS <= 30):
    raise ImproperlyConfigured('Invalid demo image timeout, attempts or retry delay bounds')
if DEMO_IMAGE_MAX_BYTES <= 0 or not DEMO_IMAGE_USER_AGENT.strip() or any(c in DEMO_IMAGE_USER_AGENT for c in '\r\n'):
    raise ImproperlyConfigured('Demo image bounds and user agent must be configured')

# Public test access is derived from one optional endpoint after base settings load.
from config.access import configure_access
configure_access(globals(), os.environ)

FUZZY_PANCAKE_ENVIRONMENT = (
    _runtime_environment
    if _runtime_environment is not None
    else os.environ.get('FUZZY_PANCAKE_ENVIRONMENT', os.environ.get('CXTRA_ENVIRONMENT', 'local'))
)
if FUZZY_PANCAKE_ENVIRONMENT not in ('local', 'production'):
    raise ImproperlyConfigured('FUZZY_PANCAKE_ENVIRONMENT must be local or production')

SALEOR_DASHBOARD_URL = os.environ.get('SALEOR_DASHBOARD_URL', '')
if SALEOR_DASHBOARD_URL:
    from urllib.parse import urlsplit
    _dashboard = urlsplit(SALEOR_DASHBOARD_URL)
    if (_dashboard.scheme not in ('https','http') or not _dashboard.hostname or _dashboard.username
            or _dashboard.password or _dashboard.query or _dashboard.fragment
            or (_dashboard.scheme == 'http' and _dashboard.hostname not in ('localhost','127.0.0.1'))):
        raise ImproperlyConfigured('SALEOR_DASHBOARD_URL must be an HTTPS URL or loopback HTTP URL without credentials/query/fragment')

if ((POLICY['products']['image_max_bytes'] + 2) // 3) * 4 + 4096 > DATA_UPLOAD_MAX_MEMORY_SIZE:
    raise ImproperlyConfigured('Product image size plus base64/JSON overhead must fit DATA_UPLOAD_MAX_MEMORY_SIZE')
if ((POLICY['stores']['logo_input_max_bytes'] + 2) // 3) * 4 + 4096 > DATA_UPLOAD_MAX_MEMORY_SIZE:
    raise ImproperlyConfigured('Store logo size plus base64/JSON overhead must fit DATA_UPLOAD_MAX_MEMORY_SIZE')

from .version import software_version, validate_version
SERVICE_VERSION = validate_version(os.environ.get("SERVICE_VERSION") or software_version())

# Administrative history cleanup is isolated from user activity collection.
from celery.schedules import crontab
CELERY_BEAT_SCHEDULE = {
    'gradesubmit-detail-retention': {'task':'apps.core.tasks.prune_gradesubmit_events','schedule':300.0,'options':{'queue':'cxtra'}},
    'product-media-cleanup': {'task': 'apps.core.tasks.maintain_product_media', 'schedule': 300.0, 'options': {'queue': 'cxtra'}},
    'direct-media-cleanup': {'task':'apps.core.tasks.prune_direct_media','schedule':300.0,'options':{'queue':'cxtra'}},
    'credit-auction-deadlines': {'task':'apps.core.tasks.advance_credit_auction_deadlines','schedule':60.0,'options':{'queue':'cxtra'}},
    'wallet-order-settlements': {'task':'apps.core.tasks.settle_fuzcake_wallet_orders','schedule':60.0,'options':{'queue':'cxtra'}},
    'notification-delivery': {'task':'apps.notifications.tasks.deliver_notifications','schedule':10.0,'options':{'queue':'cxtra'}},
    'notification-auction-clock': {'task':'apps.notifications.tasks.advance_notification_auctions','schedule':30.0,'options':{'queue':'cxtra'}},
    'notification-order-observation': {'task':'apps.notifications.tasks.observe_notification_orders','schedule':300.0,'options':{'queue':'cxtra'}},
    'notification-product-observation': {'task':'apps.notifications.tasks.observe_notification_products','schedule':300.0,'options':{'queue':'cxtra'}},
    'notification-retention': {'task':'apps.notifications.tasks.prune_notifications','schedule':crontab(hour=4,minute=30),'options':{'queue':'cxtra'}},
    'prune-grading-cases': {
        'task': 'apps.core.tasks.prune_grading_cases',
        'schedule': crontab(hour=4, minute=0),
        'options': {'queue': 'cxtra'},
    },
    'prune-activity-history': {
        'task': 'apps.core.tasks.prune_activity_history',
        'schedule': crontab(hour=3, minute=45),
        'options': {'queue': 'cxtra'},
    },
    'prune-violation-reports': {
        'task': 'apps.core.tasks.prune_violation_reports',
        'schedule': crontab(hour=3, minute=30),
        'options': {'queue': 'cxtra'},
    },
    'prune-comment-moderation-history': {
        'task': 'apps.core.tasks.prune_comment_moderation_history',
        'schedule': crontab(hour=3, minute=15),
        'options': {'queue': 'cxtra'},
    },
    'prune-account-status-history': {
        'task': 'apps.core.tasks.prune_account_status_history',
        'schedule': crontab(hour=3, minute=0),
        'options': {'queue': 'cxtra'},
    },
}

# Separate scoped order app; no token is returned in publicConfig.
SALEOR_ORDERS_APP_TOKEN = os.environ.get("SALEOR_ORDERS_APP_TOKEN", "")

# Server-only sandbox signing credentials; never included in public policy.
VNPAY_SANDBOX_TMN_CODE = os.environ.get("VNPAY_SANDBOX_TMN_CODE", "")
VNPAY_SANDBOX_HASH_SECRET = os.environ.get("VNPAY_SANDBOX_HASH_SECRET", "")

SALEOR_SHIPPING_APP_TOKEN = os.environ.get("SALEOR_SHIPPING_APP_TOKEN", "")

# Product identity is configured independently from the source repository name.
from config.experience import load_experience
EXPERIENCE = load_experience()

FUZCAKE_ENABLED = os.environ.get("FUZCAKE_ENABLED", "false").lower() == "true"
if FUZCAKE_ENABLED and not POLICY['accounts']['registration']['email_enabled']:
    raise ImproperlyConfigured('Fuzcake accounts require email registration to be enabled.')
