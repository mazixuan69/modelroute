from flask import Blueprint
from flask import request
import sys
import requests
import get_data

openai_v1 = Blueprint('openai_v1', 'openai_v1')

@openai_v1.route('/v1/chat/completions/', methods=['POST'])
def v1():
    try:
        request_keys = request.get_json().keys()
        model = request.get_json()['model']
        if 'stream' in request_keys:
            is_stream = request.get_json()['stream']
        else:
            is_stream = False
        headers_Authorization = request.headers.get('Authorization').split(' ', 1)
        api_key = headers_Authorization[1]
        is_key_model_answer = get_data.is_key_model(api_key, model)
        if is_key_model_answer == (False, False):
            print('key错误')
            return 'key_not_true', 404
        elif is_key_model_answer == (True, False):
            print('没有这个model')
            return 'model_not_true', 404
        else:
            pass
        return transformer(model, request.get_json(), is_stream, api_key)
    except:
        print('have bug!!!')
        return '404'

def transformer(model, request_data, stream, api_key):
    try:
        index, providers, n_model = get_data.read_limits(api_key, model)
        providers_data = get_data.read_base()['providers'][providers]
        base_url = providers_data['api_base_url']
        headers = {'Authorization': 'Bearer ' + providers_data['api_key'], 'Content-Type': 'application/json'}
        request_data['model'] = n_model
        response = requests.post(url=base_url, json=request_data, headers=headers)
        get_data.write_limit(api_key, model, providers)
        return response.content.decode(), response.status_code
    except:
         print('转换有bug！')
         return 'transformer_is_error', 404
