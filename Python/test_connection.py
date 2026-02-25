"""Test connection to Unreal Engine MCP"""
import socket
import json
import time

def test_connection():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    try:
        print("Attempting to connect to 127.0.0.1:55557...")
        sock.connect(('127.0.0.1', 55557))
        print("Connected! Sending command...")
        
        # Correct format: {"type": "command_name", "params": {...}}
        command = json.dumps({
            "type": "get_actors_in_level",
            "params": {}
        })
        sock.sendall((command + '\n').encode())
        print("Command sent, waiting for response...")
        
        time.sleep(1)
        response = sock.recv(16384).decode()
        print('Response received!')
        print(response)
        return True
    except Exception as e:
        print(f'Error: {type(e).__name__}: {e}')
        return False
    finally:
        sock.close()

if __name__ == '__main__':
    test_connection()
