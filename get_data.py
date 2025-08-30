import os
import sys
import json
from datetime import date

# --init--
#   --init_env--
data = 0
is_writed = False
#   --init_env--
# --init--

def init_write(f_json, today_date):
    try:
        f_json['date'] = today_date
        for keys_ in f_json["api_key"]:
            for models_ in f_json["keys_data"][keys_]["models_list"]:
                tmp_id = 0
                for _ in f_json["keys_data"][keys_]["models"][models_]:
                    f_json["keys_data"][keys_]["models"][models_][tmp_id]['use'] = 0
                    tmp_id = tmp_id + 1
        return f_json
    except:
        print('错误')
        sys.exit(1)

def is_today(f_json):
    today_date = str(date.today())
    if f_json['date'] != today_date:
        f_json = init_write(f_json, today_date)
        return False, f_json
    else:
        return True, f_json

def read_init():
    try:
        with open('data.json', 'r') as f:
            f_json = json.load(f)
            true_today, f_json = is_today(f_json)
        if true_today:
            pass
        else:
            with open('data.json', 'w') as f:
                json.dump(f_json, f, indent=4)
        global data
        data = f_json
        is_writed = True
    except:
        print('初始化失败')
        sys.exit(1)

def create_file():
    if os.path.exists('data.json'):
        pass
    else:
        print('data.json不存在')
        sys.exit(1)

def read_base():
    try:
        global data
        global is_writed
        if not is_writed:
            with open('data.json', 'r') as f:
                data = json.load(f)
        return data
    except:
        print('这代码理论一定没问题，说明你把我代码改的全是bug！！！')
        sys.exit(1)

def read_limits(api_key, model):
    index = 0
    for i in read_base()["keys_data"][api_key]['models'][model]:
        if i['use'] < i['limit']:
            return index, i['providers'], i['model_name']
        index = index + 1

def write_limit(api_key, model, origin_model, tokens=0):
    try:
        global data
        tmp_data = data
        tmp_id = 0
        is_find = False
        for i in tmp_data["keys_data"][api_key]["models"][model]:
            if origin_model != i['providers']:
                tmp_id = tmp_id + 1
                continue
            else:
                is_find = True
                break
        if not is_find:
            return 'not_origin'
        write_data = tmp_data["keys_data"][api_key]["models"][model][tmp_id]
        if write_data['type'] == 'token':
            new_use = write_data['use'] + tokens
        else:
            new_use = write_data['use'] + 1
        tmp_data["keys_data"][api_key]["models"][model][tmp_id]['use'] = new_use
        with open('data.json', 'w', encoding='utf-8') as f:
            json.dump(tmp_data, f, indent=4)
        is_writed = True
        data = tmp_data
        return 'ok'
    except:
        is_writed = False
        return 'errors'

def is_key_model(api_key, model):
    if api_key not in read_base()['api_key']:
        return False, False
    if model not in read_base()["keys_data"][api_key]['models_list']:
        return True, False
    return True, True

# --end_init--
create_file()
read_init()
# --end--init
