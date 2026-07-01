from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "{{ cookiecutter.project_name }}"
    api_token: str = "change-me"          # bearer token required by protected routes
    model_path: str = "./model.pkl"
    log_level: str = "INFO"
    port: int = {{ cookiecutter.port }}


settings = Settings()
