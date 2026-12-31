FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir \
  -i https://pypi.tuna.tsinghua.edu.cn/simple redis
COPY app.py .
CMD ["python", "app.py"]