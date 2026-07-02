from app import create_app
import json

app = create_app()

with app.test_client() as client:
    # Create multiple tasks for pagination testing
    print("Creating 5 test tasks...")
    for i in range(1, 6):
        create_response = client.post('/api/tasks', 
            json={"title": f"Task {i}", "description": f"Description {i}", "status": "todo" if i % 2 == 0 else "in_progress"},
            content_type='application/json'
        )
        print(f"  Task {i} created")
    
    print("\n" + "="*60)
    print("TEST 1: Get all tasks (page 1, default per_page)")
    print("="*60)
    response = client.get('/api/tasks')
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json, indent=2))
    
    print("\n" + "="*60)
    print("TEST 2: Get all tasks with pagination (page 1, per_page=2)")
    print("="*60)
    response = client.get('/api/tasks?page=1&per_page=2')
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json, indent=2))
    
    print("\n" + "="*60)
    print("TEST 3: Get all tasks (page 2, per_page=2)")
    print("="*60)
    response = client.get('/api/tasks?page=2&per_page=2')
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json, indent=2))
    
    print("\n" + "="*60)
    print("TEST 4: Get tasks with status filter and pagination")
    print("="*60)
    response = client.get('/api/tasks/status/todo?page=1&per_page=10')
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json, indent=2))
    
    print("\n" + "="*60)
    print("TEST 5: Test max per_page limit (requesting 500, should cap at 100)")
    print("="*60)
    response = client.get('/api/tasks?page=1&per_page=500')
    print(f"Status: {response.status_code}")
    pagination_info = response.json.get('pagination', {})
    print(f"Requested per_page: 500, Actual per_page: {pagination_info.get('per_page')}")
    print(f"(Should be capped at 100)")
