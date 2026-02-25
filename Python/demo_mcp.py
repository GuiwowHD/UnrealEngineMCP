"""Test Unreal Engine MCP - Full Demo with fresh connections"""
import socket
import json
import time

def send_command(command_type, params):
    """Send a command with a fresh connection"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    try:
        sock.connect(('127.0.0.1', 55557))
        command = json.dumps({
            "type": command_type,
            "params": params
        })
        print(f"\n>>> {command_type}: {json.dumps(params)[:80]}")
        sock.sendall((command + '\n').encode())
        time.sleep(0.3)
        response = sock.recv(32768).decode()
        result = json.loads(response) if response else None
        if result and result.get("status") == "success":
            print(f"<<< Success!")
        else:
            print(f"<<< Response: {response[:200]}")
        return result
    except Exception as e:
        print(f"<<< Error: {e}")
        return None
    finally:
        sock.close()

def main():
    print("=" * 60)
    print("Unreal Engine MCP Demo - Testing Various Features")
    print("=" * 60)
    
    # 1. Get actors
    print("\n[1] Getting actors in level...")
    send_command("get_actors_in_level", {})
    
    # 2. Create Blueprint with unique name
    print("\n[2] Creating Blueprint 'DemoActor2_MCP'...")
    send_command("create_blueprint", {
        "name": "DemoActor2_MCP",
        "parent_class": "Actor"
    })
    
    # 3. Add variable
    print("\n[3] Adding Health variable...")
    send_command("create_variable", {
        "blueprint_name": "DemoActor2_MCP",
        "variable_name": "Health",
        "variable_type": "float",
        "default_value": 100.0
    })
    
    # 4. Add Speed variable
    print("\n[4] Adding Speed variable...")
    send_command("create_variable", {
        "blueprint_name": "DemoActor2_MCP",
        "variable_name": "Speed",
        "variable_type": "float",
        "default_value": 600.0
    })
    
    # 5. Add BeginPlay event
    print("\n[5] Adding BeginPlay event...")
    send_command("add_event_node", {
        "blueprint_name": "DemoActor2_MCP",
        "event_type": "BeginPlay",
        "pos_x": 0,
        "pos_y": 0
    })
    
    # 6. Add Print node
    print("\n[6] Adding Print node...")
    send_command("add_node", {
        "blueprint_name": "DemoActor2_MCP",
        "node_type": "Print",
        "pos_x": 400,
        "pos_y": 0
    })
    
    # 7. Compile Blueprint
    print("\n[7] Compiling Blueprint...")
    send_command("compile_blueprint", {
        "name": "DemoActor2_MCP"
    })
    
    # 8. Spawn physics cube
    print("\n[8] Spawning physics cube...")
    send_command("spawn_physics_blueprint_actor", {
        "name": "PhysicsCube_MCP",
        "mesh_path": "/Engine/BasicShapes/Cube.Cube",
        "location": [0, 0, 500],
        "mass": 10.0,
        "simulate_physics": True
    })
    
    # 9. Create tower
    print("\n[9] Creating tower...")
    send_command("create_tower", {
        "height": 4,
        "base_size": 3,
        "block_size": 100.0,
        "location": [500, 0, 0],
        "tower_style": "square"
    })
    
    # 10. Create maze
    print("\n[10] Creating maze...")
    send_command("create_maze", {
        "rows": 5,
        "cols": 5,
        "cell_size": 200.0,
        "wall_height": 3,
        "location": [-500, 0, 0]
    })
    
    print("\n" + "=" * 60)
    print("Demo completed! Check UE5 Editor for results.")
    print("Look for: DemoActor2_MCP blueprint, PhysicsCube, Tower, Maze")
    print("=" * 60)

if __name__ == '__main__':
    main()
