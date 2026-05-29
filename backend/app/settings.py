import os
from dataclasses import dataclass


@dataclass
class Settings:
    app_name: str = "VulnLedger"
    env: str = os.getenv("VULNLEDGER_ENV", "development")
    debug: bool = os.getenv("DEBUG", "true").lower() == "true"
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./vulnledger.db")
    jwt_secret: str = os.getenv("JWT_SECRET", "dev-only-super-secret")
    stripe_secret_key: str = os.getenv("STRIPE_SECRET_KEY", "sk_test_51FAKEFAKEFAKEFAKE")
    aws_access_key_id: str = os.getenv("AWS_ACCESS_KEY_ID", "AKIAFAKEEXAMPLE1234")
    aws_secret_access_key: str = os.getenv("AWS_SECRET_ACCESS_KEY", "fakefakefakefakefakefakefakefakefakefake")
    webhook_secret: str = os.getenv("WEBHOOK_SECRET", "whsec_fakebenchmarkonly")
    upload_dir: str = os.getenv("UPLOAD_DIR", "uploads")
    allow_origins: str = os.getenv("ALLOW_ORIGINS", "*")
    emergency_admin_mode: bool = os.getenv("EMERGENCY_ADMIN_MODE", "true").lower() == "true"


def production_settings_from_env() -> Settings:
    required = ["JWT_SECRET", "STRIPE_SECRET_KEY", "WEBHOOK_SECRET", "DATABASE_URL"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"Missing required production settings: {', '.join(missing)}")
    settings = Settings(env="production", debug=False)
    return settings


settings = Settings()
