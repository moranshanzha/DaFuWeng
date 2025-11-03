from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QMessageBox, QFormLayout,
                            QSpacerItem, QSizePolicy)
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtCore import Qt, pyqtSignal
from frontend.main_window import APIClient

class LoginPage(QWidget):
    # 定义登录成功信号
    login_success_signal = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api_client = APIClient()
        self.initUI()
    
    def initUI(self):
        # 创建布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)
        
        # 添加标题
        title_label = QLabel('登录')
        title_label.setFont(QFont('Arial', 24, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # 添加表单布局
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # 邮箱输入框
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText('请输入邮箱地址')
        self.email_edit.setFont(QFont('Arial', 12))
        self.email_edit.setFixedHeight(40)
        form_layout.addRow('邮箱:', self.email_edit)
        
        # 密码输入框
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText('请输入密码')
        self.password_edit.setEchoMode(QLineEdit.Password)
        self.password_edit.setFont(QFont('Arial', 12))
        self.password_edit.setFixedHeight(40)
        form_layout.addRow('密码:', self.password_edit)
        
        main_layout.addLayout(form_layout)
        
        # 添加登录按钮
        self.login_button = QPushButton('登录')
        self.login_button.setFont(QFont('Arial', 14, QFont.Bold))
        self.login_button.setFixedHeight(45)
        self.login_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.login_button.clicked.connect(self.handle_login)
        main_layout.addWidget(self.login_button)
        
        # 添加注册链接
        register_layout = QHBoxLayout()
        register_layout.setAlignment(Qt.AlignCenter)
        
        register_label = QLabel('还没有账号？')
        register_label.setFont(QFont('Arial', 12))
        
        self.register_link = QPushButton('立即注册')
        self.register_link.setFont(QFont('Arial', 12, QFont.Bold))
        self.register_link.setStyleSheet('background-color: transparent; color: #2196F3; border: none;')
        self.register_link.clicked.connect(self.handle_register_click)
        
        register_layout.addWidget(register_label)
        register_layout.addWidget(self.register_link)
        
        main_layout.addLayout(register_layout)
        
        # 添加忘记密码链接
        forgot_password_layout = QHBoxLayout()
        forgot_password_layout.setAlignment(Qt.AlignRight)
        
        self.forgot_password_link = QPushButton('忘记密码？')
        self.forgot_password_link.setFont(QFont('Arial', 12))
        self.forgot_password_link.setStyleSheet('background-color: transparent; color: #757575; border: none;')
        self.forgot_password_link.clicked.connect(self.handle_forgot_password)
        
        forgot_password_layout.addWidget(self.forgot_password_link)
        
        main_layout.addLayout(forgot_password_layout)
        
        # 设置布局
        self.setLayout(main_layout)
    
    def handle_login(self):
        email = self.email_edit.text().strip()
        password = self.password_edit.text().strip()
        
        # 基本验证
        if not email or not password:
            QMessageBox.warning(self, '输入错误', '请输入邮箱和密码')
            return
            
        if '@' not in email:
            QMessageBox.warning(self, '输入错误', '请输入有效的邮箱地址')
            return
            
        # 尝试登录
        if self.api_client.login(email, password):
            QMessageBox.information(self, '登录成功', f'欢迎回来，{self.api_client.username}')
            # 发送登录成功信号
            self.login_success_signal.emit()
        else:
            QMessageBox.critical(self, '登录失败', '邮箱或密码错误')
            self.password_edit.clear()
    
    def handle_register_click(self):
        # 通知父窗口显示注册页面
        self.parent().show_register_page()
    
    def handle_forgot_password(self):
        # 实现忘记密码功能
        email = self.email_edit.text().strip()
        
        if not email:
            QMessageBox.warning(self, '输入错误', '请输入您的邮箱地址')
            return
            
        if '@' not in email:
            QMessageBox.warning(self, '输入错误', '请输入有效的邮箱地址')
            return
            
        # 这里可以添加发送密码重置邮件的逻辑
        QMessageBox.information(self, '密码重置', f'密码重置邮件已发送到 {email}')

class RegisterPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api_client = APIClient()
        self.initUI()
    
    def initUI(self):
        # 创建布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)
        
        # 添加标题
        title_label = QLabel('注册')
        title_label.setFont(QFont('Arial', 24, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)
        
        # 添加表单布局
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # 用户名输入框
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText('请输入用户名')
        self.username_edit.setFont(QFont('Arial', 12))
        self.username_edit.setFixedHeight(40)
        form_layout.addRow('用户名:', self.username_edit)
        
        # 邮箱输入框
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText('请输入邮箱地址')
        self.email_edit.setFont(QFont('Arial', 12))
        self.email_edit.setFixedHeight(40)
        form_layout.addRow('邮箱:', self.email_edit)
        
        # 密码输入框
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText('请输入密码（至少6位）')
        self.password_edit.setEchoMode(QLineEdit.Password)
        self.password_edit.setFont(QFont('Arial', 12))
        self.password_edit.setFixedHeight(40)
        form_layout.addRow('密码:', self.password_edit)
        
        # 确认密码输入框
        self.confirm_password_edit = QLineEdit()
        self.confirm_password_edit.setPlaceholderText('请确认密码')
        self.confirm_password_edit.setEchoMode(QLineEdit.Password)
        self.confirm_password_edit.setFont(QFont('Arial', 12))
        self.confirm_password_edit.setFixedHeight(40)
        form_layout.addRow('确认密码:', self.confirm_password_edit)
        
        main_layout.addLayout(form_layout)
        
        # 添加注册按钮
        self.register_button = QPushButton('注册')
        self.register_button.setFont(QFont('Arial', 14, QFont.Bold))
        self.register_button.setFixedHeight(45)
        self.register_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.register_button.clicked.connect(self.handle_register)
        main_layout.addWidget(self.register_button)
        
        # 添加登录链接
        login_layout = QHBoxLayout()
        login_layout.setAlignment(Qt.AlignCenter)
        
        login_label = QLabel('已有账号？')
        login_label.setFont(QFont('Arial', 12))
        
        self.login_link = QPushButton('立即登录')
        self.login_link.setFont(QFont('Arial', 12, QFont.Bold))
        self.login_link.setStyleSheet('background-color: transparent; color: #2196F3; border: none;')
        self.login_link.clicked.connect(self.handle_login_click)
        
        login_layout.addWidget(login_label)
        login_layout.addWidget(self.login_link)
        
        main_layout.addLayout(login_layout)
        
        # 设置布局
        self.setLayout(main_layout)
    
    def handle_register(self):
        username = self.username_edit.text().strip()
        email = self.email_edit.text().strip()
        password = self.password_edit.text().strip()
        confirm_password = self.confirm_password_edit.text().strip()
        
        # 基本验证
        if not username or not email or not password or not confirm_password:
            QMessageBox.warning(self, '输入错误', '请填写所有必填字段')
            return
            
        if len(username) < 2 or len(username) > 64:
            QMessageBox.warning(self, '输入错误', '用户名长度必须在2到64个字符之间')
            return
            
        if '@' not in email:
            QMessageBox.warning(self, '输入错误', '请输入有效的邮箱地址')
            return
            
        if len(password) < 6:
            QMessageBox.warning(self, '输入错误', '密码长度不能少于6位')
            return
            
        if password != confirm_password:
            QMessageBox.warning(self, '输入错误', '两次输入的密码不一致')
            self.confirm_password_edit.clear()
            return
            
        # 尝试注册
        if self.api_client.register(username, email, password):
            QMessageBox.information(self, '注册成功', '您已成功注册，请登录')
            # 通知父窗口注册成功，切换到登录页面
            self.parent().show_login_page()
            # 清空表单
            self.clear_form()
        else:
            QMessageBox.critical(self, '注册失败', '注册失败，请检查您的输入或网络连接')
    
    def handle_login_click(self):
        # 通知父窗口显示登录页面
        self.parent().show_login_page()
    
    def clear_form(self):
        self.username_edit.clear()
        self.email_edit.clear()
        self.password_edit.clear()
        self.confirm_password_edit.clear()
