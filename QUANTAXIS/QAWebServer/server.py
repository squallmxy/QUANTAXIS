# coding:utf-8
#
# The MIT License (MIT)
#
# Copyright (c) 2016-2018 yutiansut/QUANTAXIS
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
import asyncio
import os
from string import Template
import sys

import tornado
from QUANTAXIS import __version__
from QUANTAXIS.QAUtil.QASetting import QASETTING
from QUANTAXIS.QAWebServer.basehandles import QABaseHandler
from QUANTAXIS.QAWebServer.commandhandler import (CommandHandler,
                                                  CommandHandlerWS,
                                                  RunnerHandler)
from QUANTAXIS.QAWebServer.schedulehandler import (QAScheduleQuery,
                                                   QASchedulerHandler,
                                                   init_scheduler)
from QUANTAXIS.QAWebServer.qifiserver import QAQIFI_Handler, QAQIFIS_Handler, QAQIFIS_REALTIME_Handler
from tornado.options import (define, options, parse_command_line,
                             parse_config_file)
from tornado.web import Application, RequestHandler, authenticated


class QIFIWebHandler(QABaseHandler):
    """QIFI 账户管理可视化页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'qifi.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class SchedulerWebHandler(QABaseHandler):
    """调度器监控可视化页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'scheduler.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class BacktestWebHandler(QABaseHandler):
    """回测任务提交可视化页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'backtest.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class APIWebHandler(QABaseHandler):
    """API 调试工具页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'api.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class QIFIRealtimeWebHandler(QABaseHandler):
    """实时账户管理可视化页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'qifirealtime.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class CommandWebHandler(QABaseHandler):
    """命令执行可视化页面"""

    def get(self):
        tmpl = os.path.join(os.path.dirname(__file__), 'templates', 'commandweb.html')
        with open(tmpl, encoding='utf-8') as f:
            html = f.read()
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(html)


class INDEX(QABaseHandler):

    def get(self):
        html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>QUANTAXIS WebServer 2.0</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); min-height: 100vh; color: #e4e4e4; }
        .container { max-width: 1000px; margin: 0 auto; padding: 40px 20px; }
        .header { text-align: center; margin-bottom: 50px; }
        .header h1 { font-size: 2.5em; color: #00d4ff; margin-bottom: 10px; }
        .header p { color: #888; font-size: 1.1em; }
        .version { display: inline-block; background: #00d4ff22; color: #00d4ff; padding: 4px 12px; border-radius: 20px; font-size: 0.9em; margin-top: 10px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; }
        .card { background: rgba(255,255,255,0.05); border-radius: 12px; padding: 25px; border: 1px solid rgba(255,255,255,0.1); transition: transform 0.2s, box-shadow 0.2s; }
        .card:hover { transform: translateY(-3px); box-shadow: 0 10px 30px rgba(0,0,0,0.3); }
        .card h3 { color: #00d4ff; margin-bottom: 15px; font-size: 1.2em; }
        .card p { color: #999; line-height: 1.6; margin-bottom: 15px; }
        .card .method { display: inline-block; background: #00d4ff33; color: #00d4ff; padding: 3px 10px; border-radius: 4px; font-size: 0.85em; font-weight: bold; }
        .card a { color: #00d4ff; text-decoration: none; display: inline-block; margin-top: 10px; }
        .card a:hover { text-decoration: underline; }
        .footer { text-align: center; margin-top: 50px; color: #555; font-size: 0.9em; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>QUANTAXIS WebServer</h1>
            <p>量化金融分析框架 - 后端服务已启动</p>
            <span class="version">v$version</span>
        </div>
        <div class="grid">
            <div class="card">
                <span class="method">HTML</span>
                <h3>QIFI 管理</h3>
                <p>账户、持仓、交易历史、月度盈亏</p>
                <a href="/qifiweb">→ /qifiweb</a>
            </div>
            <div class="card">
                <span class="method">HTML</span>
                <h3>实时账户</h3>
                <p>实盘账户、组合监控</p>
                <a href="/qifirealtimeweb">→ /qifirealtimeweb</a>
            </div>
            <div class="card">
                <span class="method">HTML</span>
                <h3>调度器监控</h3>
                <p>查看/添加/删除调度任务</p>
                <a href="/schedulerweb">→ /schedulerweb</a>
            </div>
            <div class="card">
                <span class="method">HTML</span>
                <h3>回测任务</h3>
                <p>提交回测、WebSocket 实时输出</p>
                <a href="/backtestweb">→ /backtestweb</a>
            </div>
            <div class="card">
                <span class="method">HTML</span>
                <h3>命令执行</h3>
                <p>输入命令、WebSocket 实时输出</p>
                <a href="/commandweb">→ /commandweb</a>
            </div>
            <div class="card">
                <span class="method">HTML</span>
                <h3>API 调试</h3>
                <p>可视化调用和调试所有接口</p>
                <a href="/apiweb">→ /apiweb</a>
            </div>
        </div>
        <div class="footer">
            <p>Powered by QUANTAXIS | $host</p>
        </div>
    </div>
</body>
</html>"""
        self.set_header('Content-Type', 'text/html; charset=UTF-8')
        self.write(Template(html).substitute(version=__version__, host=self.request.host))


class QAUserhander(QABaseHandler):
    def get(self):
        self.write({'status': 200, 'result':{'user_cookie': 'xx'}})

#term_manager = SingleTermManager(shell_command=['bash'])
handlers = [
    (r"/",
     INDEX),
    (r"/qifiweb",
     QIFIWebHandler),
    (r"/schedulerweb",
     SchedulerWebHandler),
    (r"/backtestweb",
     BacktestWebHandler),
    (r"/apiweb",
     APIWebHandler),
    (r"/qifirealtimeweb",
     QIFIRealtimeWebHandler),
    (r"/commandweb",
     CommandWebHandler),
    (r"/command/run",
     CommandHandler),
    (r"/command/runws",
     CommandHandlerWS),
    (r"/command/runbacktest",
     RunnerHandler),
    (r"/scheduler/map/?", QASchedulerHandler),
    (r"/scheduler/query", QAScheduleQuery),
    (r"/qifi", QAQIFI_Handler),
    (r"/qifis", QAQIFIS_Handler),
    (r"/qifirealtime", QAQIFIS_REALTIME_Handler),
    (r"/user", QAUserhander)

]


def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    define("port", default=8010, type=int, help="服务器监听端口号")

    define("address", default='0.0.0.0', type=str, help='服务器地址')
    define("content", default=[], type=str, multiple=True, help="控制台输出内容")

    parse_command_line()
    port = options.port
    address = options.address
    scheduler = init_scheduler()

    start_server(handlers, address, port)


def start_server(handlers, address='0.0.0.0', port=8010):
    apps = Application(
        handlers=handlers,
        debug=True,
        autoreload=True,
        compress_response=True
    )
    
    print('========WELCOME QUANTAXIS_WEBSERVER 2.0 ============')
    print('QUANTAXIS VERSION: {}'.format(__version__))
    print('QUANTAXIS WEBSERVER is Listening on: http://{}:{}'.format(address, port))
    print('请打开浏览器/使用JavaScript等来使用该后台, 并且不要关闭当前命令行窗口')
    apps.listen(port, address=address)

    tornado.ioloop.IOLoop.current().start()


if __name__ == '__main__':
    main()
