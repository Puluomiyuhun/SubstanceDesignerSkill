"""
HTTP Server 模块 - 在 QThread 中运行，通过 Signal/Slot 调度到主线程。
"""

import json
import traceback
from http.server import HTTPServer, BaseHTTPRequestHandler
try:
    from PySide6 import QtCore
except ImportError:
    from PySide2 import QtCore

from .commands import CommandRegistry


class MainThreadHandler(QtCore.QObject):
    """
    主线程命令处理器。
    通过 BlockingQueuedConnection 接收来自 HTTP 线程的请求，
    在主线程中安全调用 sd.api。
    """
    _execute_signal = QtCore.Signal(dict, dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._registry = CommandRegistry()
        # 连接信号到自身槽函数，BlockingQueuedConnection 保证在主线程执行并阻塞调用方直到完成
        self._execute_signal.connect(self._handle_command, QtCore.Qt.BlockingQueuedConnection)

    def dispatch(self, request_data):
        """
        从 HTTP 线程调用。发射信号并阻塞等待主线程执行完毕。
        返回结果字典。
        """
        result = {}
        self._execute_signal.emit(request_data, result)
        return result

    def _handle_command(self, request_data, result):
        """在主线程中执行，可安全调用 sd.api。"""
        command = request_data.get("command", "")
        params = request_data.get("params", {})

        try:
            cmd_result = self._registry.execute(command, params)
            result["ok"] = True
            result["data"] = cmd_result
        except Exception as e:
            result["ok"] = False
            result["error"] = str(e)
            result["traceback"] = traceback.format_exc()


class _RequestHandler(BaseHTTPRequestHandler):
    """HTTP 请求处理器。"""

    def do_POST(self):
        if self.path != "/execute":
            self._send_json(404, {"ok": False, "error": "未知路径: {}".format(self.path)})
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length)) if length > 0 else {}
        except (json.JSONDecodeError, ValueError) as e:
            self._send_json(400, {"ok": False, "error": "JSON 解析失败: {}".format(str(e))})
            return

        # 调度到主线程执行
        result = self.server.main_handler.dispatch(body)
        self._send_json(200, result)

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"ok": True, "status": "running"})
        elif self.path == "/commands":
            registry = self.server.main_handler._registry
            commands = registry.list_commands()
            self._send_json(200, {"ok": True, "commands": commands})
        else:
            self._send_json(404, {"ok": False, "error": "未知路径: {}".format(self.path)})

    def _send_json(self, code, data):
        response = json.dumps(data, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, format, *args):
        """重写日志，输出到 SD 控制台。"""
        print("[Claude Bridge] {}".format(format % args))


class ServerThread(QtCore.QThread):
    """在后台线程中运行 HTTP Server。"""

    def __init__(self, host, port, main_handler, parent=None):
        super().__init__(parent)
        self._host = host
        self._port = port
        self._main_handler = main_handler
        self._server = None

    def run(self):
        self._server = HTTPServer((self._host, self._port), _RequestHandler)
        self._server.main_handler = self._main_handler
        print("[Claude Bridge] HTTP Server 已启动: http://{}:{}".format(self._host, self._port))
        self._server.serve_forever()

    def stop(self):
        if self._server:
            self._server.shutdown()
            print("[Claude Bridge] HTTP Server 已关闭")
