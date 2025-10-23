# Copyright (c) 2025 三只松鼠
#
# This file is part of DeepseaAgent.
#
# All rights reserved.
# Licensed under the MIT License.

import time
import logger
import utils
from agent.start import process_one
from flask_socketio import SocketIO

"""
Flask + Socket.IO 单问答服务入口。
"""

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # 允许所有域名访问
socketio = SocketIO(app, cors_allowed_origins="*",logger=True,engineio_logger=True)
logger.init_logger_with_flask(socketio)

def run(test_question,socketio):
    vote_res = process_one({'answer': '', 'id': "测试问题", 'question': test_question},socketio)
    return vote_res.final_answer.answer


@app.route('/process', methods=['POST'])
def process_message():
    data = request.get_json()
    input_message = data['message']
    result = run(input_message,socketio)
    return jsonify({'result': result})

def main():
    # 启动前加载配置（单问答所需）
    utils.load_api_config()
    utils.load_module_config()

    socketio.run(app,host='0.0.0.0', port=5000, debug=True,allow_unsafe_werkzeug=True)


if __name__ == "__main__":
    logger.init()
    start_time = time.time()
    logger.info(
        "------------------------------【程序开始】------------------------------"
    )
    main()
    end_time = time.time()
    elapsed_time_minutes = (end_time - start_time) / 60
    logger.debug(f"【程序运行时间】 {elapsed_time_minutes:.2f} 分钟")
    logger.info(
        "------------------------------【程序结束】------------------------------"
    )
