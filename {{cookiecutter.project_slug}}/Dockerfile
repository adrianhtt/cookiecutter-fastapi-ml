FROM python:{{ cookiecutter.python_version }}-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml ./
COPY app ./app
RUN pip install --no-cache-dir . && useradd -m appuser
USER appuser
EXPOSE {{ cookiecutter.port }}
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "{{ cookiecutter.port }}"]
