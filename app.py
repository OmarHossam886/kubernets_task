import os
from flask import Flask



# option_a = os.getenv('OPTION_A', "Cats")
# option_b = os.getenv('OPTION_B', "Dogs")
# hostname = socket.gethostname()

app = Flask(__name__)

# gunicorn_error_logger = logging.getLogger('gunicorn.error')
# app.logger.handlers.extend(gunicorn_error_logger.handlers)
# app.logger.setLevel(logging.INFO)

# def get_redis():
#     if not hasattr(g, 'redis'):
#         g.redis = Redis(host="redis", db=0, socket_timeout=5)
#     return g.redis

@app.route("/")
def home():
    color = os.environ.get("COLOR", "blue")
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Color App</titile></head>
    <body style="background-color:{color}; display:flex; justify-content:center; align-items:center; height:100vh margin:0;">
        <h1 style="color:white; font-family:Arial,sans-serif; font-size:4rem; text-shadow:2px 2px 4px rgba(0,0,0,0.5);">
            COLOR = {color}
        </h1>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
