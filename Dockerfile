FROM python:3.10-bookworm

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY ./app/deployment_demo_code.py /code/app/deployment_demo_code.py

CMD [ "fastapi", "run", "app/deployment_demo_code.py", "--proxy-headers", "--port", "8000" ]