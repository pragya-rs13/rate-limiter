# Rate Limiter Demo
This is a simple demo for showcasing rate limit filter implementation in Python FastAPI
Note: does not handle complex logic

### Rate Limiting Algorithms in repo:
1. Token Bucket Algorithm
2. Fixed Window Counter Algorithm

### Requirements:
1. Python 3.11
2. uv for python

### Setup:
1. create venv:
```bash
uv venv demo
```
2. activate venv:

mac/linux:
```bash
source demo/bin/activate
```
windows:
```bash
./demo/bin/activate
```

3. install dependencies:
```bash
uv pip install -r requirements.txt
```
4. Run server:
```bash
python main.py
```

***The Requests will be served at: `localhost:8001`***
