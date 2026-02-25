"""Test connection to Unreal Engine MCP - Create Blueprint"""
import socket
import json
import time

def send_command(sock, command_type, params):
    """Send a command and wait for response"""
    command = json.dumps({
        "type": command_type,
        "params": params
    })
    print(f"Sending: {command}")
    sock.sendall((command + '\n').encode())
    time.sleep(0.5)
    try:
        response = sock.recv(16384).decode()
        print(f"Response: {response}")
        return response
    except Exception as e:
        print(f"No response: {e}")
        return None

def test_blueprint():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    try:
        print("Connecting to UE5...")
        sock.connect(('127.0.0.1', 55557))
        print("Connected!")
        
        # Create a simple Blueprint
        result = send_command(sock, "create_blueprint", {
            "name": "TestActor_MCP",
            "parent_class": "Actor"
        })
        
        print("Done!")
        return True
    except Exception as e:
        print(f'Error: {type(e).__name__}: {e}')
        return False
    finally:
        sock.close()

if __name__ == '__main__':
    test_blueprint()
