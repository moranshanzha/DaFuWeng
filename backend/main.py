from flask import Blueprint, render_template, jsonify
from flask_login import current_user, login_required
from backend import db
from backend.models import User, Log, Resource

# 创建主蓝图
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    if current_user.is_authenticated:
        return render_template('main/dashboard.html', title='控制台')
    return render_template('main/index.html', title='首页')

@bp.route('/dashboard')
@login_required
def dashboard():
    # 获取用户统计信息
    logs_count = Log.query.filter_by(user_id=current_user.id).count()
    resources_count = Resource.query.filter_by(user_id=current_user.id).count()
    active_skin = Resource.query.filter_by(user_id=current_user.id, file_type='skin', is_active=True).first()
    active_model = Resource.query.filter_by(user_id=current_user.id, file_type='model', is_active=True).first()
    
    # 获取最近的日志
    recent_logs = Log.query.filter_by(user_id=current_user.id).order_by(Log.created_at.desc()).limit(5).all()
    
    return render_template('main/dashboard.html', title='控制台',
                         logs_count=logs_count,
                         resources_count=resources_count,
                         active_skin=active_skin,
                         active_model=active_model,
                         recent_logs=recent_logs)

@bp.route('/api/statistics')
@login_required
def api_statistics():
    """API端点：获取用户统计信息"""
    logs_count = Log.query.filter_by(user_id=current_user.id).count()
    resources_count = Resource.query.filter_by(user_id=current_user.id).count()
    
    return jsonify({
        'logs_count': logs_count,
        'resources_count': resources_count
    })
