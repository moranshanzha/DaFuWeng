import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QStackedWidget, QMenuBar, QMenu, 
                            QAction, QToolBar, QStatusBar, QLabel, QPushButton,
                            QMessageBox)
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt, QThread, pyqtSignal
import requests
from frontend.login_page import LoginPage, RegisterPage
from frontend.logs_page import LogsPage
from frontend.resources_page import ResourcesPage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()
        
        # 初始化API客户端
        self.api_client = APIClient()
        
        # 检查登录状态
        self.check_login_status()
    
    def initUI(self):
        # 设置窗口基本属性
        self.setWindowTitle('大富翁——清华之旅')
        self.setGeometry(100, 100, 1080, 680)
        self.setMinimumSize(800, 500)
        
        # 创建菜单栏
        self.create_menu_bar()
        
        # 创建工具栏
        self.create_tool_bar()
        
        # 创建状态栏
        self.create_status_bar()
        
        # 创建中央部件和布局
        self.central_widget = QStackedWidget()
        self.setCentralWidget(self.central_widget)
        
        # 创建各种页面
        self.create_pages()
        
        # 连接登录成功信号
        self.login_page.login_success_signal.connect(self.on_login_success)
        
        # 显示初始页面
        self.show_login_page()
    
    def create_menu_bar(self):
        menubar = self.menuBar()
        
        # 文件菜单
        file_menu = menubar.addMenu('文件')
        
        exit_action = QAction(QIcon('exit.png'), '退出', self)
        exit_action.setShortcut('Ctrl+Q')
        exit_action.setStatusTip('退出应用')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 编辑菜单
        edit_menu = menubar.addMenu('编辑')
        
        # 视图菜单
        view_menu = menubar.addMenu('视图')
        
        # 帮助菜单
        help_menu = menubar.addMenu('帮助')
    
    def create_tool_bar(self):
        toolbar = self.addToolBar('工具')
        
        # 添加工具按钮
        login_action = QAction(QIcon('login.png'), '登录', self)
        login_action.setStatusTip('登录')
        login_action.triggered.connect(self.show_login_page)
        toolbar.addAction(login_action)
        
        register_action = QAction(QIcon('register.png'), '注册', self)
        register_action.setStatusTip('注册')
        register_action.triggered.connect(self.show_register_page)
        toolbar.addAction(register_action)
        
        dashboard_action = QAction(QIcon('dashboard.png'), '控制台', self)
        dashboard_action.setStatusTip('控制台')
        dashboard_action.triggered.connect(self.show_dashboard_page)
        toolbar.addAction(dashboard_action)
        
        logs_action = QAction(QIcon('logs.png'), '日志', self)
        logs_action.setStatusTip('日志管理')
        logs_action.triggered.connect(self.show_logs_page)
        toolbar.addAction(logs_action)
        
        resources_action = QAction(QIcon('resources.png'), '资源', self)
        resources_action.setStatusTip('资源管理')
        resources_action.triggered.connect(self.show_resources_page)
        toolbar.addAction(resources_action)
        
        settings_action = QAction(QIcon('settings.png'), '设置', self)
        settings_action.setStatusTip('设置')
        settings_action.triggered.connect(self.show_settings_page)
        toolbar.addAction(settings_action)
    
    def create_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage('欢迎使用大富翁——清华之旅')
    
    def create_pages(self):
        # 登录页面
        self.login_page = LoginPage(self)
        self.central_widget.addWidget(self.login_page)
        
        # 注册页面
        self.register_page = RegisterPage(self)
        self.central_widget.addWidget(self.register_page)
        
        # 控制台页面
        self.dashboard_page = QWidget()
        self.central_widget.addWidget(self.dashboard_page)
        
        # 日志页面
        self.logs_page = LogsPage(self)
        self.central_widget.addWidget(self.logs_page)
        
        # 资源页面
        self.resources_page = ResourcesPage(self)
        self.central_widget.addWidget(self.resources_page)
        
        # 设置页面
        self.settings_page = QWidget()
        self.central_widget.addWidget(self.settings_page)
        
        # 初始化页面内容
        self.init_dashboard_page()
    
    def show_login_page(self):
        self.central_widget.setCurrentWidget(self.login_page)
        self.status_bar.showMessage('登录')
    
    def show_register_page(self):
        self.central_widget.setCurrentWidget(self.register_page)
        self.status_bar.showMessage('注册')
    
    def on_login_success(self):
        """处理登录成功事件"""
        self.status_bar.showMessage(f'欢迎回来，{self.login_page.api_client.username}')
        self.show_dashboard_page()
    
    def login_success(self):
        """供LoginPage调用的登录成功方法"""
        # 这里可以添加更多登录成功后的处理
        self.on_login_success()
    
    def init_dashboard_page(self):
        """初始化控制台页面"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        
        # 添加标题
        title_label = QLabel('控制台')
        title_label.setFont(QFont('Arial', 20, QFont.Bold))
        title_label.setMargin(10)
        layout.addWidget(title_label)
        
        # 添加一些示例信息
        info_layout = QHBoxLayout()
        info_layout.setSpacing(20)
        
        # 日志统计
        logs_widget = QWidget()
        logs_layout = QVBoxLayout(logs_widget)
        logs_widget.setStyleSheet('background-color: #E3F2FD; border-radius: 10px; padding: 15px;')
        
        logs_title = QLabel('我的日志')
        logs_title.setFont(QFont('Arial', 14, QFont.Bold))
        logs_layout.addWidget(logs_title)
        
        self.logs_count_label = QLabel('0')
        self.logs_count_label.setFont(QFont('Arial', 24, QFont.Bold))
        self.logs_count_label.setAlignment(Qt.AlignCenter)
        logs_layout.addWidget(self.logs_count_label)
        
        info_layout.addWidget(logs_widget)
        
        # 资源统计
        resources_widget = QWidget()
        resources_layout = QVBoxLayout(resources_widget)
        resources_widget.setStyleSheet('background-color: #C8E6C9; border-radius: 10px; padding: 15px;')
        
        resources_title = QLabel('我的资源')
        resources_title.setFont(QFont('Arial', 14, QFont.Bold))
        resources_layout.addWidget(resources_title)
        
        self.resources_count_label = QLabel('0')
        self.resources_count_label.setFont(QFont('Arial', 24, QFont.Bold))
        self.resources_count_label.setAlignment(Qt.AlignCenter)
        resources_layout.addWidget(self.resources_count_label)
        
        info_layout.addWidget(resources_widget)
        
        layout.addLayout(info_layout)
        
        # 添加刷新按钮
        refresh_button = QPushButton('刷新数据')
        refresh_button.setFont(QFont('Arial', 12))
        refresh_button.setFixedHeight(35)
        refresh_button.clicked.connect(self.refresh_dashboard_data)
        layout.addWidget(refresh_button)
        
        # 添加占位符
        layout.addStretch()
        
        self.dashboard_page.setLayout(layout)
    
    def refresh_dashboard_data(self):
        """刷新控制台数据"""
        if not self.login_page.api_client.is_authenticated():
            return
            
        try:
            # 从API获取统计数据
            response = self.login_page.api_client.session.get(f'{self.login_page.api_client.base_url}/api/statistics')
            response.raise_for_status()
            
            data = response.json()
            self.logs_count_label.setText(str(data['logs_count']))
            self.resources_count_label.setText(str(data['resources_count']))
            
            self.status_bar.showMessage('数据刷新成功')
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '刷新失败', f'数据刷新失败: {e}')
    
    def show_dashboard_page(self):
        if not self.api_client.is_authenticated():
            self.status_bar.showMessage('请先登录')
            self.show_login_page()
            return
        self.central_widget.setCurrentWidget(self.dashboard_page)
        self.status_bar.showMessage('控制台')
    
    def show_logs_page(self):
        if not self.api_client.is_authenticated():
            self.status_bar.showMessage('请先登录')
            self.show_login_page()
            return
        self.central_widget.setCurrentWidget(self.logs_page)
        self.status_bar.showMessage('日志管理')
    
    def show_resources_page(self):
        if not self.api_client.is_authenticated():
            self.status_bar.showMessage('请先登录')
            self.show_login_page()
            return
        self.central_widget.setCurrentWidget(self.resources_page)
        self.status_bar.showMessage('资源管理')
    
    def show_settings_page(self):
        self.central_widget.setCurrentWidget(self.settings_page)
        self.status_bar.showMessage('设置')
    
    def check_login_status(self):
        # 检查本地是否有保存的登录信息
        if self.api_client.load_session():
            self.status_bar.showMessage(f'欢迎回来，{self.api_client.username}')
            self.show_dashboard_page()
        else:
            self.show_login_page()

class APIClient:
    def __init__(self):
        self.base_url = 'http://localhost:5000'
        self.session = requests.Session()
        self.username = None
        self.user_id = None
        self.access_token = None
        self.refresh_token = None
        # 添加用户代理
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def login(self, email, password):
        try:
            response = self.session.post(f'{self.base_url}/auth/login', json={
                'email': email,
                'password': password
            })
            response.raise_for_status()
            
            # 登录成功，保存会话信息
            data = response.json()
            self.username = data.get('username')
            self.user_id = data.get('user_id')
            self.access_token = data.get('access_token')
            self.refresh_token = data.get('refresh_token')
            
            # 设置Authorization头
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
            
            self.save_session()
            return True
        except requests.exceptions.RequestException as e:
            print(f'登录失败: {e}')
            return False
    
    def register(self, username, email, password):
        try:
            response = self.session.post(f'{self.base_url}/auth/register', json={
                'username': username,
                'email': email,
                'password': password,
                'password2': password
            })
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f'注册失败: {e}')
            return False
    
    def logout(self):
        try:
            response = self.session.get(f'{self.base_url}/auth/logout')
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f'登出失败: {e}')
        finally:
            self.clear_session()
    
    def refresh_access_token(self):
        """刷新访问令牌"""
        if not self.refresh_token:
            return False
            
        try:
            response = self.session.post(f'{self.base_url}/auth/refresh', json={
                'refresh_token': self.refresh_token
            })
            response.raise_for_status()
            
            data = response.json()
            self.access_token = data.get('access_token')
            
            # 更新Authorization头
            self.session.headers.update({
                'Authorization': f'Bearer {self.access_token}'
            })
            
            self.save_session()
            return True
        except requests.exceptions.RequestException as e:
            print(f'刷新令牌失败: {e}')
            self.clear_session()
            return False
    
    def is_authenticated(self):
        return self.access_token is not None
    
    def save_session(self):
        # 保存会话信息到本地文件
        with open('session.json', 'w') as f:
            import json
            session_data = {
                'username': self.username,
                'user_id': self.user_id,
                'access_token': self.access_token,
                'refresh_token': self.refresh_token
            }
            json.dump(session_data, f)
    
    def load_session(self):
        try:
            with open('session.json', 'r') as f:
                import json
                session_data = json.load(f)
                self.username = session_data.get('username')
                self.user_id = session_data.get('user_id')
                self.access_token = session_data.get('access_token')
                self.refresh_token = session_data.get('refresh_token')
                
                # 设置Authorization头
                if self.access_token:
                    self.session.headers.update({
                        'Authorization': f'Bearer {self.access_token}'
                    })
                
                return self.is_authenticated()
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        return False
    
    def clear_session(self):
        self.username = None
        self.user_id = None
        self.access_token = None
        self.refresh_token = None
        
        # 移除Authorization头
        if 'Authorization' in self.session.headers:
            del self.session.headers['Authorization']
            
        try:
            import os
            os.remove('session.json')
        except:
            pass

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
