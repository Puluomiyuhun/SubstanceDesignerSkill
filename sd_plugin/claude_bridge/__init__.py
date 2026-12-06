"""Substance Designer Skill bridge: live node discovery and typed authoring."""
import sd
try:
    from PySide6.QtGui import QAction
except ImportError:
    from PySide2.QtWidgets import QAction
from .server import Bridge

_bridge = None
_menu = None
_status = None

def _start_server():
    global _bridge
    if _bridge is None:
        _bridge = Bridge()
    if _status:
        _status.setText('Running: 127.0.0.1:58900')

def _stop_server():
    global _bridge
    if _bridge is not None:
        _bridge.close()
        _bridge.deleteLater()
        _bridge = None
    if _status:
        _status.setText('Stopped')

def initializeSDPlugin():
    global _menu, _status, Bridge
    if _bridge is not None:
        return
    # Designer reloads the entry module but retains imported child modules.
    # Reload them only after the previous bridge has been shut down.
    import importlib
    from . import commands, server
    importlib.reload(commands)
    importlib.reload(server)
    Bridge = server.Bridge
    _start_server()
    ui = sd.getContext().getSDApplication().getQtForPythonUIMgr()
    _menu = ui.newMenu('Designer Skill', 'claude_bridge_menu')
    _status = QAction('Running: 127.0.0.1:58900', _menu)
    _status.setEnabled(False)
    _menu.addAction(_status)
    for label, callback in (('Start bridge', _start_server), ('Stop bridge', _stop_server)):
        action = QAction(label, _menu)
        action.triggered.connect(callback)
        _menu.addAction(action)
    print('[Designer Skill] Bridge 2.0.0 loaded on 127.0.0.1:58900')

def uninitializeSDPlugin():
    global _menu, _status
    _stop_server()
    if _menu is not None:
        sd.getContext().getSDApplication().getQtForPythonUIMgr().deleteMenu('claude_bridge_menu')
    _menu = _status = None
