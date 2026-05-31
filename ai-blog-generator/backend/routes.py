from flask import Blueprint, request, jsonify
from utils import generate_blog
import os

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/generate', methods=['POST'])
def generate_blog_route():
    data = request.get_json()
    
    topic = data.get('topic')
    tone = data.get('tone', 'informative')
    length = data.get('length', 'medium')
    
    if not topic:
        return jsonify({'error': 'Topic is required'}), 400
    
    try:
        blog_content = generate_blog(topic, tone, length)
        return jsonify({'blog': blog_content})
    except Exception as e:
        return jsonify({'error': str(e)}), 500