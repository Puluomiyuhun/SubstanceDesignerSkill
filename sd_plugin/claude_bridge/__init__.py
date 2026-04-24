"""
Claude Bridge - Substance Designer 远程控制插件
在 SD 中启动一个本地 HTTP Server，接收来自 Claude 的命令并执行。

安装方法：
将 claude_bridge 文件夹复制到：
%USERPROFILE%\\Documents\\Adobe\\Adobe Substance 3D Designer\\python\\sduserplugins\\

重启 SD 后插件自动加载。
"""

import sd
try:
    from PySide6 import QtWidgets
except ImportError:
    from PySide2 import QtWidgets

from .server import ServerThread, MainThreadHandler

_server_thread = None
_handler = None

HOST = "127.0.0.1"
PORT = 58900


def initializeSDPlugin():
    """SD 插件初始化入口，启动 HTTP Server。"""
    global _server_thread, _handler

    _handler = MainThreadHandler()
    _server_thread = ServerThread(HOST, PORT, _handler)
    _server_thread.start()

    # 在 SD 菜单栏添加入口
    app = sd.getContext().getSDApplication()
    ui_mgr = app.getQtForPythonUIMgr()
    menu = ui_mgr.newMenu("Claude Bridge", "claude_bridge_menu")

    act_status = QtWidgets.QAction("状态: 运行中 (端口 {})".format(PORT), menu)
    act_status.setEnabled(False)
    menu.addAction(act_status)

    act_stop = QtWidgets.QAction("停止服务", menu)
    act_stop.triggered.connect(_stop_server)
    menu.addAction(act_stop)

    act_start = QtWidgets.QAction("启动服务", menu)
    act_start.triggered.connect(_start_server)
    menu.addAction(act_start)

    print("[Claude Bridge] 插件已加载，HTTP Server 运行在 {}:{}".format(HOST, PORT))


def uninitializeSDPlugin():
    """SD 插件卸载，关闭 HTTP Server。"""
    global _server_thread
    if _server_thread and _server_thread.isRunning():
        _server_thread.stop()
        _server_thread.wait(5000)
    print("[Claude Bridge] 插件已卸载")


def _stop_server():
    global _server_thread
    if _server_thread and _server_thread.isRunning():
        _server_thread.stop()
        _server_thread.wait(5000)
        print("[Claude Bridge] 服务已停止")


def _start_server():
    global _server_thread, _handler
    if _server_thread and _server_thread.isRunning():
        print("[Claude Bridge] 服务已在运行中")
        return
    _server_thread = ServerThread(HOST, PORT, _handler)
    _server_thread.start()
    print("[Claude Bridge] 服务已启动，端口 {}".format(PORT))
