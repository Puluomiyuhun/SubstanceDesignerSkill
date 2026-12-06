"""Loopback HTTP bridge; all SDK calls run on Qt's main thread."""
import json
import os
import secrets
import traceback
from pathlib import Path
from sd.api.apiexception import APIException
try:
    from PySide6 import QtCore, QtNetwork
except ImportError:
    from PySide2 import QtCore, QtNetwork
from .commands import CommandRegistry

VERSION = '2.0.0'
MAX_BODY = 2 * 1024 * 1024

class Bridge(QtCore.QObject):
    def __init__(self, host='127.0.0.1', port=58900, parent=None):
        super().__init__(parent)
        if host != '127.0.0.1':
            raise ValueError('Bridge only supports loopback')
        self.registry = CommandRegistry()
        self.token = secrets.token_urlsafe(32)
        self.buffers = {}
        self.timers = {}
        self.server = QtNetwork.QTcpServer(self)
        if not self.server.listen(QtNetwork.QHostAddress.LocalHost, port):
            raise RuntimeError(self.server.errorString())
        self.server.newConnection.connect(self._accept)
        self.session_path = Path(__file__).with_name('session.json')
        tmp = self.session_path.with_suffix('.tmp')
        tmp.write_text(json.dumps({'host': host, 'port': self.server.serverPort(),
            'token': self.token, 'pid': os.getpid(), 'version': VERSION}), encoding='utf-8')
        os.replace(str(tmp), str(self.session_path))

    def _accept(self):
        while self.server.hasPendingConnections():
            client = self.server.nextPendingConnection()
            self.buffers[client] = bytearray()
            client.readyRead.connect(lambda c=client: self._read(c))
            client.disconnected.connect(lambda c=client: self._forget(c))
            timer = QtCore.QTimer(client)
            self.timers[client] = timer
            timer.setSingleShot(True)
            timer.timeout.connect(client.abort)
            timer.start(15000)

    def _forget(self, client):
        self.buffers.pop(client, None)
        self.timers.pop(client, None)
        client.deleteLater()

    def _send(self, client, status, payload):
        body = json.dumps(payload, ensure_ascii=False, default=str).encode('utf-8')
        header = ('HTTP/1.1 {0} {1}\r\nContent-Type: application/json; charset=utf-8\r\n'
                  'Content-Length: {2}\r\nConnection: close\r\nCache-Control: no-store\r\n\r\n').format(
                  status, 'OK' if status == 200 else 'Error', len(body)).encode('ascii')
        client.write(header + body)
        client.disconnectFromHost()
        self.buffers.pop(client, None)

    def _read(self, client):
        if client not in self.buffers:
            return
        buf = self.buffers[client]
        buf.extend(bytes(client.readAll()))
        if len(buf) > MAX_BODY + 16384:
            return self._send(client, 413, {'ok': False, 'error': 'Request too large'})
        if b'\r\n\r\n' not in buf:
            if len(buf) > 16384:
                self._send(client, 431, {'ok': False, 'error': 'Headers too large'})
            return
        raw_header, body = bytes(buf).split(b'\r\n\r\n', 1)
        try:
            lines = raw_header.decode('iso-8859-1').split('\r\n')
            method, path, protocol = lines[0].split(' ', 2)
            headers = dict((k.strip().lower(), v.strip()) for k, v in (line.split(':', 1) for line in lines[1:]))
            length = int(headers.get('content-length', '0'))
            if length < 0 or length > MAX_BODY or 'transfer-encoding' in headers:
                raise ValueError('Invalid request length')
        except Exception as exc:
            return self._send(client, 400, {'ok': False, 'error': str(exc)})
        if len(body) < length:
            return
        self.buffers.pop(client, None)
        timer = self.timers.pop(client, None)
        if timer is not None:
            timer.stop()
        if 'origin' in headers:
            return self._send(client, 403, {'ok': False, 'error': 'Browser origins are not accepted'})
        if method == 'GET' and path == '/health':
            return self._send(client, 200, {'ok': True, 'status': 'running', 'version': VERSION,
                'pid': os.getpid(), 'authentication': 'Bearer token from plugin session.json'})
        if not secrets.compare_digest(headers.get('authorization', '').encode('utf-8'), ('Bearer ' + self.token).encode('ascii')):
            return self._send(client, 401, {'ok': False, 'error': 'Missing or invalid local bridge token'})
        if method == 'GET' and path == '/commands':
            return self._send(client, 200, {'ok': True, 'commands': self.registry.list_commands()})
        if method != 'POST' or path != '/execute':
            return self._send(client, 404, {'ok': False, 'error': 'Unknown endpoint'})
        try:
            request = json.loads(body[:length].decode('utf-8'))
            if not isinstance(request, dict) or not isinstance(request.get('params', {}), dict):
                raise ValueError('Expected command and params object')
            data = self.registry.execute(request.get('command', ''), request.get('params', {}))
            response = {'ok': True, 'data': data}
        except (Exception, APIException) as exc:
            response = {'ok': False, 'error': str(exc), 'traceback': traceback.format_exc()}
        self._send(client, 200, response)

    def close(self):
        self.server.close()
        for client in list(self.timers):
            client.abort()
        self.buffers.clear()
        self.timers.clear()
        try:
            session = json.loads(self.session_path.read_text(encoding='utf-8'))
            if session.get('token') == self.token:
                self.session_path.unlink()
        except (OSError, ValueError):
            pass
