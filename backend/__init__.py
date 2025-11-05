import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from flask_jwt_extended import JWTManager
from .config import Config
from logstash_async.handler import AsynchronousLogstashHandler
from logstash_async.formatter import FlaskLogstashFormatter
import logging
from logging.handlers import RotatingFileHandler

# 创建扩展实例
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'
mail = Mail()
jwt = JWTManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # 确保上传文件夹存在
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    
    # 初始化扩展
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    jwt.init_app(app)
    
    # 配置日志
    configure_logging(app)
    
    # 注册蓝图
    from backend.main import bp as main_bp
    app.register_blueprint(main_bp)
    
    from backend.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from backend.logs import bp as logs_bp
    app.register_blueprint(logs_bp, url_prefix='/logs')
    
    from backend.resources import bp as resources_bp
    app.register_blueprint(resources_bp, url_prefix='/resources')
    
    return app

def configure_logging(app):
    # 设置日志级别
    app.logger.setLevel(logging.INFO)
    
    # 创建文件日志处理器
    if not os.path.exists('logs'):
        os.mkdir('logs')
    file_handler = RotatingFileHandler('logs/dafuweng.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    
    # 添加Logstash日志处理器
    if app.config['LOGSTASH_HOST'] and app.config['LOGSTASH_PORT']:
        logstash_handler = AsynchronousLogstashHandler(
            host=app.config['LOGSTASH_HOST'],
            port=app.config['LOGSTASH_PORT'],
            database_path=None,
        )
        logstash_formatter = FlaskLogstashFormatter()
        logstash_handler.setFormatter(logstash_formatter)
        logstash_handler.setLevel(logging.INFO)
        app.logger.addHandler(logstash_handler)
    
    app.logger.info('DaFuWeng application startup')
