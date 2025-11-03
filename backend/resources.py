import os
import secrets
from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify, send_from_directory
from flask_login import current_user, login_required
from werkzeug.utils import secure_filename
from backend import db
from backend.models import Resource
from backend.forms import ResourceForm
from backend.config import Config
from PIL import Image

# 创建资源管理蓝图
bp = Blueprint('resources', __name__)

def allowed_file(filename):
    """检查文件扩展名是否被允许"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

def generate_unique_filename(filename):
    """生成唯一文件名"""
    filename = secure_filename(filename)
    name, ext = os.path.splitext(filename)
    unique_filename = f"{name}_{secrets.token_hex(8)}{ext}"
    return unique_filename

def save_file(file):
    """保存文件到服务器"""
    if not file or not allowed_file(file.filename):
        raise ValueError('不允许的文件类型')
    
    filename = generate_unique_filename(file.filename)
    file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
    
    # 保存文件
    file.save(file_path)
    
    return filename

@bp.route('/')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    resources = Resource.query.filter_by(user_id=current_user.id).order_by(Resource.created_at.desc()).paginate(
        page=page, per_page=10, error_out=False)
    next_url = url_for('resources.index', page=resources.next_num) if resources.has_next else None
    prev_url = url_for('resources.index', page=resources.prev_num) if resources.has_prev else None
    return render_template('resources/index.html', title='我的资源', resources=resources.items, next_url=next_url, prev_url=prev_url)

@bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    form = ResourceForm()
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('没有选择文件', 'danger')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('没有选择文件', 'danger')
            return redirect(request.url)
        
        try:
            filename = save_file(file)
            
            # 创建资源记录
            resource = Resource(
                filename=filename,
                original_filename=file.filename,
                file_type=request.form['file_type'],
                description=request.form.get('description', ''),
                owner=current_user
            )
            
            db.session.add(resource)
            db.session.commit()
            
            flash('文件上传成功', 'success')
            return redirect(url_for('resources.index'))
        except Exception as e:
            flash(f'文件上传失败: {str(e)}', 'danger')
            return redirect(request.url)
    
    return render_template('resources/upload.html', title='上传资源', form=form)

@bp.route('/<int:resource_id>')
@login_required
def detail(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    if resource.owner != current_user:
        flash('您没有权限访问此资源', 'danger')
        return redirect(url_for('resources.index'))
    return render_template('resources/detail.html', title=resource.original_filename, resource=resource)

@bp.route('/<int:resource_id>/delete', methods=['POST'])
@login_required
def delete(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    if resource.owner != current_user:
        flash('您没有权限删除此资源', 'danger')
        return redirect(url_for('resources.index'))
    
    try:
        # 删除文件
        file_path = os.path.join(Config.UPLOAD_FOLDER, resource.filename)
        if os.path.exists(file_path):
            os.remove(file_path)
        
        # 删除数据库记录
        db.session.delete(resource)
        db.session.commit()
        
        flash('资源已成功删除', 'success')
    except Exception as e:
        flash(f'删除资源失败: {str(e)}', 'danger')
    
    return redirect(url_for('resources.index'))

@bp.route('/<int:resource_id>/activate', methods=['POST'])
@login_required
def activate(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    if resource.owner != current_user:
        flash('您没有权限操作此资源', 'danger')
        return redirect(url_for('resources.index'))
    
    try:
        # 取消所有同类型资源的激活状态
        Resource.query.filter_by(user_id=current_user.id, file_type=resource.file_type, is_active=True).update({'is_active': False})
        
        # 激活当前资源
        resource.is_active = True
        db.session.commit()
        
        flash(f'{resource.original_filename}已设为当前使用的{"皮肤" if resource.file_type == "skin" else "人物模型"}', 'success')
    except Exception as e:
        flash(f'操作失败: {str(e)}', 'danger')
    
    return redirect(url_for('resources.index'))

@bp.route('/uploads/<filename>')
@login_required
def uploaded_file(filename):
    """提供文件下载或预览"""
    # 检查文件是否属于当前用户
    resource = Resource.query.filter_by(filename=filename, user_id=current_user.id).first()
    if not resource:
        flash('您没有权限访问此文件', 'danger')
        return redirect(url_for('resources.index'))
    
    return send_from_directory(Config.UPLOAD_FOLDER, filename)

@bp.route('/active')
@login_required
def active_resources():
    """获取当前激活的资源"""
    active_skin = Resource.query.filter_by(user_id=current_user.id, file_type='skin', is_active=True).first()
    active_model = Resource.query.filter_by(user_id=current_user.id, file_type='model', is_active=True).first()
    
    return jsonify({
        'skin': active_skin.to_dict() if active_skin else None,
        'model': active_model.to_dict() if active_model else None
    })

@bp.route('/types/<file_type>')
@login_required
def resources_by_type(file_type):
    """按类型获取资源列表"""
    if file_type not in ['skin', 'model']:
        flash('无效的资源类型', 'danger')
        return redirect(url_for('resources.index'))
    
    resources = Resource.query.filter_by(user_id=current_user.id, file_type=file_type).order_by(Resource.created_at.desc()).all()
    return render_template('resources/type.html', title=f'{"皮肤" if file_type == "skin" else "人物模型"}列表', resources=resources, file_type=file_type)
