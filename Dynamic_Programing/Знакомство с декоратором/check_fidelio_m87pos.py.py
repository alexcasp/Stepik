#!/usr/bin/env python3
import socket
import sys
import time
import traceback

host = sys.argv[1]
port = int(sys.argv[2])
timeout = 60  # Увеличенный таймаут

# Варианты запросов для тестирования
requests = [
    f'<?xml version="1.0"?><Active Date="{{date}}" Time="{{time}}" InterfaceFamily="PO" VerNum="6.2"/>',
    f'<?xml version="1.0"?><Active Date="{{date}}" Time="{{time}}" InterfaceFamily="PO" VerNum="6.2" WSNum="000000091"/>',
    f'<?xml version="1.0"?><Active Date="{{date}}" Time="{{time}}" InterfaceFamily="PO" VerNum="6.2" UserID="2902" WSNum="000000091"/>'
]

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    print(f"Connecting to {host}:{port}...")
    sock.connect((host, port))
    current_date = time.strftime("%y%m%d")
    current_time = time.strftime("%H%M%S")

    for request_template in requests:
        request = request_template.format(date=current_date, time=current_time)
        print(f"Sending request: {request}")
        sock.sendall(request.encode('utf-8'))
        try:
            response = sock.recv(32768).decode(errors='ignore')  # Увеличенный буфер
            print(f"Response: {response}")
            if '<LinkAlive' in response or '<LinkEnd' in response:
                print(1)  # Интерфейс отвечает корректно
                break
            else:
                print(0)  # Некорректный ответ
        except socket.timeout:
            print(f"0: Timeout after {timeout} seconds for request: {request}")
        except socket.error as e:
            print(f"0: Socket error for request {request}: {str(e)}")
        time.sleep(1)  # Пауза между запросами
    sock.close()
except socket.timeout:
    print(f"0: Timeout after {timeout} seconds during connection")
except socket.error as e:
    print(f"0: Socket error during connection: {str(e)}")
except Exception as e:
    print(f"0: Unexpected error: {str(e)}")
    traceback.print_exc()