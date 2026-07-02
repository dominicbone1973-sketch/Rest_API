"""
API routes for task management
"""
from flask import Blueprint, request, jsonify
from database import db
from models import Task, TaskStatus
from utils import PaginationParams, paginate_query, create_pagination_response
from datetime import datetime
import logging

tasks_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')
logger = logging.getLogger(__name__)


def validate_task_data(data):
    """Validate task input data"""
    errors = {}
    
    if not data.get('title'):
        errors['title'] = 'Title is required'
    elif len(str(data.get('title')).strip()) == 0:
        errors['title'] = 'Title cannot be empty'
    
    if 'status' in data:
        valid_statuses = [status.value for status in TaskStatus]
        if data['status'] not in valid_statuses:
            errors['status'] = f'Status must be one of {valid_statuses}'
    
    return errors


@tasks_bp.route('', methods=['GET'])
def get_all_tasks():
    """Get all tasks with optional filtering and pagination"""
    try:
        # Get pagination parameters
        pagination = PaginationParams.from_request(max_per_page=100)
        
        # Get filter parameters
        status = request.args.get('status')
        
        # Build query
        query = Task.query
        
        # Apply status filter if provided
        if status:
            valid_statuses = [s.value for s in TaskStatus]
            if status not in valid_statuses:
                return jsonify({'error': f'Invalid status. Must be one of {valid_statuses}'}), 400
            query = query.filter_by(status=status)
        
        # Apply ordering
        query = query.order_by(Task.created_at.desc())
        
        # Get paginated results
        result = paginate_query(query, page=pagination.page, per_page=pagination.per_page)
        
        return jsonify(create_pagination_response(
            items=result['items'],
            total=result['pagination']['total'],
            page=result['pagination']['page'],
            per_page=result['pagination']['per_page']
        )), 200
    
    except Exception as e:
        logger.error(f'Error fetching tasks: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500


@tasks_bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        return jsonify({
            'success': True,
            'data': task.to_dict()
        }), 200
    
    except Exception as e:
        logger.error(f'Error fetching task {task_id}: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500


@tasks_bp.route('', methods=['POST'])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Validate input
        errors = validate_task_data(data)
        if errors:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Create new task
        task = Task(
            title=data['title'].strip(),
            description=data.get('description', '').strip(),
            status=data.get('status', TaskStatus.TODO.value)
        )
        
        db.session.add(task)
        db.session.commit()
        
        logger.info(f'Task created: {task.id}')
        
        return jsonify({
            'success': True,
            'message': 'Task created successfully',
            'data': task.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error creating task: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500


@tasks_bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Validate input
        errors = validate_task_data(data)
        if errors:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Update fields
        if 'title' in data:
            task.title = data['title'].strip()
        if 'description' in data:
            task.description = data['description'].strip()
        if 'status' in data:
            task.status = data['status']
        
        task.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        logger.info(f'Task updated: {task.id}')
        
        return jsonify({
            'success': True,
            'message': 'Task updated successfully',
            'data': task.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error updating task {task_id}: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500


@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    try:
        task = Task.query.get(task_id)
        
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        db.session.delete(task)
        db.session.commit()
        
        logger.info(f'Task deleted: {task_id}')
        
        return jsonify({
            'success': True,
            'message': 'Task deleted successfully'
        }), 200
    
    except Exception as e:
        db.session.rollback()
        logger.error(f'Error deleting task {task_id}: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500


@tasks_bp.route('/status/<status>', methods=['GET'])
def get_tasks_by_status(status):
    """Get all tasks with a specific status with pagination"""
    try:
        # Validate status
        valid_statuses = [s.value for s in TaskStatus]
        if status not in valid_statuses:
            return jsonify({'error': f'Invalid status. Must be one of {valid_statuses}'}), 400
        
        # Get pagination parameters
        pagination = PaginationParams.from_request(max_per_page=100)
        
        # Build query
        query = Task.query.filter_by(status=status).order_by(Task.created_at.desc())
        
        # Get paginated results
        result = paginate_query(query, page=pagination.page, per_page=pagination.per_page)
        
        return jsonify(create_pagination_response(
            items=result['items'],
            total=result['pagination']['total'],
            page=result['pagination']['page'],
            per_page=result['pagination']['per_page']
        )), 200
    
    except Exception as e:
        logger.error(f'Error fetching tasks by status: {str(e)}')
        return jsonify({'error': 'Internal server error'}), 500
