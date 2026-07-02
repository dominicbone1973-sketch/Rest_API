"""
Utility functions for the Tasks API
"""
from flask import request


class PaginationParams:
    """Helper class to extract and validate pagination parameters"""
    
    def __init__(self, page=None, per_page=None, max_per_page=100):
        """
        Initialize pagination parameters from request args
        
        Args:
            page: Current page (defaults to 1)
            per_page: Items per page (defaults to 10, max 100)
            max_per_page: Maximum allowed per_page value
        """
        self.page = max(1, int(page or 1))
        self.per_page = max(1, min(int(per_page or 10), max_per_page))
        self.max_per_page = max_per_page
    
    @classmethod
    def from_request(cls, max_per_page=100):
        """Extract pagination params from Flask request args"""
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        return cls(page=page, per_page=per_page, max_per_page=max_per_page)
    
    def to_dict(self):
        """Convert to dictionary for JSON response"""
        return {
            'page': self.page,
            'per_page': self.per_page,
            'total': 0,  # Will be set by caller
            'pages': 0   # Will be set by caller
        }


def paginate_query(query, page=1, per_page=10):
    """
    Apply pagination to a SQLAlchemy query
    
    Args:
        query: SQLAlchemy query object
        page: Current page (must be >= 1)
        per_page: Items per page (must be >= 1, typically <= 100)
    
    Returns:
        Paginated query result with metadata
    """
    page = max(1, page)
    per_page = max(1, min(per_page, 100))
    
    paginated = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return {
        'items': [item.to_dict() if hasattr(item, 'to_dict') else item for item in paginated.items],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': paginated.total,
            'pages': paginated.pages
        }
    }


def create_pagination_response(items, total, page, per_page, success=True):
    """
    Create a standardized pagination response
    
    Args:
        items: List of items to return
        total: Total count of items
        page: Current page number
        per_page: Items per page
        success: Whether the request was successful
    
    Returns:
        Dictionary formatted for JSON response
    """
    pages = (total + per_page - 1) // per_page if total > 0 else 0
    
    return {
        'success': success,
        'data': items,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': total,
            'pages': pages
        }
    }
