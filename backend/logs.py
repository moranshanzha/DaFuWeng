from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import current_user, login_required
from backend import db
from backend.models import Log
from backend.forms import LogForm
from datetime import datetime

# 创建日志蓝图
bp = Blueprint('logs', __name__)

@bp.route('/')
@bp.route('/index')
@login_required
def index():
    page = request.args.get('page', 1, type=int)
    logs = Log.query.filter_by(user_id=current_user.id).order_by(Log.updated_at.desc()).paginate(
        page=page, per_page=10, error_out=False)
    next_url = url_for('logs.index', page=logs.next_num) if logs.has_next else None
    prev_url = url_for('logs.index', page=logs.prev_num) if logs.has_prev else None
    return render_template('logs/index.html', title='我的日志', logs=logs.items, next_url=next_url, prev_url=prev_url)

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = LogForm()
    if form.validate_on_submit():
        log = Log(
            title=form.title.data,
            content=form.content.data,
            category=form.category.data,
            tags=form.tags.data,
            author=current_user
        )
        db.session.add(log)
        db.session.commit()
        flash('日志已成功创建', 'success')
        return redirect(url_for('logs.index'))
    return render_template('logs/create.html', title='创建日志', form=form)

@bp.route('/<int:log_id>')
@login_required
def detail(log_id):
    log = Log.query.get_or_404(log_id)
    if log.author != current_user:
        flash('您没有权限访问此日志', 'danger')
        return redirect(url_for('logs.index'))
    return render_template('logs/detail.html', title=log.title, log=log)

@bp.route('/<int:log_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(log_id):
    log = Log.query.get_or_404(log_id)
    if log.author != current_user:
        flash('您没有权限编辑此日志', 'danger')
        return redirect(url_for('logs.index'))
    form = LogForm(obj=log)
    if form.validate_on_submit():
        log.title = form.title.data
        log.content = form.content.data
        log.category = form.category.data
        log.tags = form.tags.data
        db.session.commit()
        flash('日志已成功更新', 'success')
        return redirect(url_for('logs.detail', log_id=log.id))
    return render_template('logs/edit.html', title='编辑日志', form=form, log=log)

@bp.route('/<int:log_id>/delete', methods=['POST'])
@login_required
def delete(log_id):
    log = Log.query.get_or_404(log_id)
    if log.author != current_user:
        flash('您没有权限删除此日志', 'danger')
        return redirect(url_for('logs.index'))
    db.session.delete(log)
    db.session.commit()
    flash('日志已成功删除', 'success')
    return redirect(url_for('logs.index'))

@bp.route('/search')
@login_required
def search():
    query = request.args.get('q', '')
    category = request.args.get('category', '')
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    
    logs_query = Log.query.filter_by(user_id=current_user.id)
    
    if query:
        logs_query = logs_query.filter(Log.title.ilike(f'%{query}%') | Log.content.ilike(f'%{query}%'))
    
    if category:
        logs_query = logs_query.filter(Log.category == category)
    
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            logs_query = logs_query.filter(Log.created_at >= start)
        except ValueError:
            flash('无效的开始日期格式', 'warning')
    
    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d')
            logs_query = logs_query.filter(Log.created_at <= end)
        except ValueError:
            flash('无效的结束日期格式', 'warning')
    
    page = request.args.get('page', 1, type=int)
    logs = logs_query.order_by(Log.updated_at.desc()).paginate(
        page=page, per_page=10, error_out=False)
    
    next_url = url_for('logs.search', q=query, category=category, start_date=start_date, end_date=end_date, page=logs.next_num) if logs.has_next else None
    prev_url = url_for('logs.search', q=query, category=category, start_date=start_date, end_date=end_date, page=logs.prev_num) if logs.has_prev else None
    
    return render_template('logs/search.html', title='搜索日志', logs=logs.items, next_url=next_url, prev_url=prev_url, query=query, category=category, start_date=start_date, end_date=end_date)

@bp.route('/categories')
@login_required
def categories():
    """获取所有分类"""
    categories = Log.query.filter_by(user_id=current_user.id).with_entities(Log.category).distinct().all()
    categories_list = [cat[0] for cat in categories if cat[0]]  # 过滤掉空分类
    return jsonify(categories_list)
