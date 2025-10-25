from flask import Flask
import redis
import os

app = Flask(__name__)

# Get Redis connection details from environment variables (with defaults)
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", 6379))

# Connect to Redis
r = redis.StrictRedis(host=redis_host, port=redis_port, decode_responses=True)

@app.route('/')
def home():
    return "Welcome to the Flask Redis Application!"

@app.route('/count')
def count():
    # Increment visit counter in Redis
    visits = r.incr('visit_count')
    return f"This page has been visited {visits} times."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
