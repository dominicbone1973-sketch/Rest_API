from app import create_app
import json

app = create_app()

with app.test_client() as client:
    # Create a task
    print("Creating a task...")
    create_response = client.post('/api/tasks', 
        json={"title": "Learn Flask", "description": "Build REST APIs with Flask", "status": "in_progress"},
        content_type='application/json'
    )
    print(f"Create Status: {create_response.status_code}")
    print(f"Create Response: {json.dumps(create_response.json, indent=2)}\n")
    
    # Get all tasks
    print("Getting all tasks...")
    get_response = client.get('/api/tasks')
    print(f"Get Status: {get_response.status_code}")
    print(f"Get Response: {json.dumps(get_response.json, indent=2)}")
