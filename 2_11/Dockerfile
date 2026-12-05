FROM python:3.14-slim
WORKDIR /usr/src/app
COPY csb-project/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY csb-project/ .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
