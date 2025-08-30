from flask import Flask
import uuid
from openai_v1 import openai_v1

app = Flask(__name__)

access_token = str(uuid.uuid1())
print('access_token是:' + access_token)

port = input('输入您想使用的端口号：')

app.url_map.strict_slashes = False
app.register_blueprint(openai_v1)
app.run(host='0.0.0.0', port=port)
