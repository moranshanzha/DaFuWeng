from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QMessageBox, QFormLayout,
                            QSpacerItem, QSizePolicy, QTableWidget, QTableWidgetItem,
                            QTextEdit, QDialog, QComboBox, QCalendarWidget, QSplitter,
                            QHeaderView)
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtCore import Qt, pyqtSignal, QDate
import requests

class LogsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api_client = parent.login_page.api_client
        self.initUI()
        self.load_logs()
    
    def initUI(self):
        # 创建主布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # 创建顶部布局（标题和操作按钮）
        top_layout = QHBoxLayout()
        
        # 标题
        title_label = QLabel('日志管理')
        title_label.setFont(QFont('Arial', 20, QFont.Bold))
        top_layout.addWidget(title_label)
        
        # 搜索框
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText('搜索日志...')
        self.search_edit.setFont(QFont('Arial', 12))
        self.search_edit.setFixedWidth(300)
        self.search_edit.textChanged.connect(self.load_logs)
        top_layout.addWidget(self.search_edit)
        
        # 占位符
        top_layout.addStretch()
        
        # 创建日志按钮
        self.create_log_button = QPushButton('创建日志')
        self.create_log_button.setFont(QFont('Arial', 12))
        self.create_log_button.setFixedHeight(35)
        self.create_log_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.create_log_button.clicked.connect(self.show_create_log_dialog)
        top_layout.addWidget(self.create_log_button)
        
        main_layout.addLayout(top_layout)
        
        # 创建日志列表
        self.logs_table = QTableWidget()
        self.logs_table.setColumnCount(4)
        self.logs_table.setHorizontalHeaderLabels(['标题', '分类', '创建时间', '更新时间'])
        self.logs_table.horizontalHeader().setStretchLastSection(True)
        self.logs_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.logs_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.logs_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.logs_table.doubleClicked.connect(self.show_log_detail)
        main_layout.addWidget(self.logs_table)
        
        # 创建底部布局（操作按钮）
        bottom_layout = QHBoxLayout()
        
        # 编辑按钮
        self.edit_button = QPushButton('编辑')
        self.edit_button.setFont(QFont('Arial', 12))
        self.edit_button.setFixedHeight(35)
        self.edit_button.setStyleSheet('background-color: #2196F3; color: white; border: none; border-radius: 5px;')
        self.edit_button.clicked.connect(self.show_edit_log_dialog)
        bottom_layout.addWidget(self.edit_button)
        
        # 删除按钮
        self.delete_button = QPushButton('删除')
        self.delete_button.setFont(QFont('Arial', 12))
        self.delete_button.setFixedHeight(35)
        self.delete_button.setStyleSheet('background-color: #F44336; color: white; border: none; border-radius: 5px;')
        self.delete_button.clicked.connect(self.handle_delete_log)
        bottom_layout.addWidget(self.delete_button)
        
        # 刷新按钮
        self.refresh_button = QPushButton('刷新')
        self.refresh_button.setFont(QFont('Arial', 12))
        self.refresh_button.setFixedHeight(35)
        self.refresh_button.setStyleSheet('background-color: #9E9E9E; color: white; border: none; border-radius: 5px;')
        self.refresh_button.clicked.connect(self.load_logs)
        bottom_layout.addWidget(self.refresh_button)
        
        main_layout.addLayout(bottom_layout)
        
        # 设置布局
        self.setLayout(main_layout)
    
    def load_logs(self):
        """加载日志列表"""
        if not self.api_client.is_authenticated():
            return
            
        try:
            search_query = self.search_edit.text().strip()
            url = f'{self.api_client.base_url}/logs'
            
            if search_query:
                url = f'{url}?q={search_query}'
                
            response = self.api_client.session.get(url)
            response.raise_for_status()
            
            logs = response.json()
            
            # 更新表格
            self.logs_table.setRowCount(len(logs))
            
            for row, log in enumerate(logs):
                title_item = QTableWidgetItem(log['title'])
                category_item = QTableWidgetItem(log['category'] if log['category'] else '')
                created_at_item = QTableWidgetItem(log['created_at'].split('T')[0])
                updated_at_item = QTableWidgetItem(log['updated_at'].split('T')[0])
                
                self.logs_table.setItem(row, 0, title_item)
                self.logs_table.setItem(row, 1, category_item)
                self.logs_table.setItem(row, 2, created_at_item)
                self.logs_table.setItem(row, 3, updated_at_item)
                
                # 存储日志ID
                self.logs_table.setVerticalHeaderItem(row, QTableWidgetItem(str(log['id'])))
                
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '加载失败', f'日志加载失败: {e}')
    
    def show_log_detail(self, index):
        """显示日志详情"""
        log_id = int(self.logs_table.verticalHeaderItem(index.row()).text())
        
        try:
            response = self.api_client.session.get(f'{self.api_client.base_url}/logs/{log_id}')
            response.raise_for_status()
            
            log = response.json()
            
            # 创建详情对话框
            detail_dialog = QDialog(self)
            detail_dialog.setWindowTitle(log['title'])
            detail_dialog.setGeometry(200, 200, 800, 600)
            
            layout = QVBoxLayout()
            
            # 标题
            title_label = QLabel(log['title'])
            title_label.setFont(QFont('Arial', 18, QFont.Bold))
            layout.addWidget(title_label)
            
            # 元数据
            meta_layout = QHBoxLayout()
            
            category_label = QLabel(f'分类: {log["category"] if log["category"] else "未分类"}')
            category_label.setFont(QFont('Arial', 12))
            meta_layout.addWidget(category_label)
            
            created_at_label = QLabel(f'创建时间: {log["created_at"].split("T")[0]}')
            created_at_label.setFont(QFont('Arial', 12))
            meta_layout.addWidget(created_at_label)
            
            updated_at_label = QLabel(f'更新时间: {log["updated_at"].split("T")[0]}')
            updated_at_label.setFont(QFont('Arial', 12))
            meta_layout.addWidget(updated_at_label)
            
            meta_layout.addStretch()
            layout.addLayout(meta_layout)
            
            # 标签
            if log['tags']:
                tags_label = QLabel(f'标签: {log["tags"]}')
                tags_label.setFont(QFont('Arial', 12))
                layout.addWidget(tags_label)
            
            # 内容
            content_label = QLabel('内容:')
            content_label.setFont(QFont('Arial', 14, QFont.Bold))
            layout.addWidget(content_label)
            
            content_text = QTextEdit()
            content_text.setPlainText(log['content'])
            content_text.setReadOnly(True)
            content_text.setFont(QFont('Arial', 12))
            layout.addWidget(content_text)
            
            # 关闭按钮
            close_button = QPushButton('关闭')
            close_button.setFont(QFont('Arial', 12))
            close_button.setFixedHeight(35)
            close_button.clicked.connect(detail_dialog.close)
            layout.addWidget(close_button)
            
            detail_dialog.setLayout(layout)
            detail_dialog.exec_()
            
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '加载失败', f'日志详情加载失败: {e}')
    
    def show_create_log_dialog(self):
        """显示创建日志对话框"""
        dialog = LogFormDialog(self, self.api_client, mode='create')
        if dialog.exec_():
            self.load_logs()
    
    def show_edit_log_dialog(self):
        """显示编辑日志对话框"""
        selected_row = self.logs_table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, '操作提示', '请先选择一条日志')
            return
            
        log_id = int(self.logs_table.verticalHeaderItem(selected_row).text())
        
        dialog = LogFormDialog(self, self.api_client, mode='edit', log_id=log_id)
        if dialog.exec_():
            self.load_logs()
    
    def handle_delete_log(self):
        """处理删除日志"""
        selected_row = self.logs_table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, '操作提示', '请先选择一条日志')
            return
            
        log_id = int(self.logs_table.verticalHeaderItem(selected_row).text())
        log_title = self.logs_table.item(selected_row, 0).text()
        
        reply = QMessageBox.question(self, '确认删除', f'确定要删除日志"{log_title}"吗？',
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                response = self.api_client.session.delete(f'{self.api_client.base_url}/logs/{log_id}')
                response.raise_for_status()
                
                QMessageBox.information(self, '删除成功', '日志已成功删除')
                self.load_logs()
                
            except requests.exceptions.RequestException as e:
                QMessageBox.warning(self, '删除失败', f'日志删除失败: {e}')

class LogFormDialog(QDialog):
    def __init__(self, parent=None, api_client=None, mode='create', log_id=None):
        super().__init__(parent)
        self.api_client = api_client
        self.mode = mode
        self.log_id = log_id
        
        if mode == 'create':
            self.setWindowTitle('创建日志')
        else:
            self.setWindowTitle('编辑日志')
            self.load_log_data()
            
        self.initUI()
    
    def initUI(self):
        # 创建布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)
        
        # 创建表单布局
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # 标题输入框
        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText('请输入日志标题')
        self.title_edit.setFont(QFont('Arial', 12))
        self.title_edit.setFixedHeight(40)
        form_layout.addRow('标题:', self.title_edit)
        
        # 分类输入框
        self.category_edit = QLineEdit()
        self.category_edit.setPlaceholderText('请输入日志分类')
        self.category_edit.setFont(QFont('Arial', 12))
        self.category_edit.setFixedHeight(40)
        form_layout.addRow('分类:', self.category_edit)
        
        # 标签输入框
        self.tags_edit = QLineEdit()
        self.tags_edit.setPlaceholderText('请输入标签，以逗号分隔')
        self.tags_edit.setFont(QFont('Arial', 12))
        self.tags_edit.setFixedHeight(40)
        form_layout.addRow('标签:', self.tags_edit)
        
        # 内容输入框
        form_layout.addRow('内容:', self.create_content_editor())
        
        main_layout.addLayout(form_layout)
        
        # 创建按钮布局
        button_layout = QHBoxLayout()
        
        # 保存按钮
        self.save_button = QPushButton('保存')
        self.save_button.setFont(QFont('Arial', 12))
        self.save_button.setFixedHeight(35)
        self.save_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.save_button.clicked.connect(self.handle_save)
        button_layout.addWidget(self.save_button)
        
        # 取消按钮
        cancel_button = QPushButton('取消')
        cancel_button.setFont(QFont('Arial', 12))
        cancel_button.setFixedHeight(35)
        cancel_button.setStyleSheet('background-color: #9E9E9E; color: white; border: none; border-radius: 5px;')
        cancel_button.clicked.connect(self.close)
        button_layout.addWidget(cancel_button)
        
        main_layout.addLayout(button_layout)
        
        # 设置布局
        self.setLayout(main_layout)
    
    def create_content_editor(self):
        """创建内容编辑器"""
        self.content_edit = QTextEdit()
        self.content_edit.setPlaceholderText('请输入日志内容')
        self.content_edit.setFont(QFont('Arial', 12))
        self.content_edit.setMinimumHeight(300)
        return self.content_edit
    
    def load_log_data(self):
        """加载日志数据（编辑模式下）"""
        try:
            response = self.api_client.session.get(f'{self.api_client.base_url}/logs/{self.log_id}')
            response.raise_for_status()
            
            log = response.json()
            
            self.title_edit.setText(log['title'])
            self.category_edit.setText(log['category'] if log['category'] else '')
            self.tags_edit.setText(log['tags'] if log['tags'] else '')
            self.content_edit.setPlainText(log['content'])
            
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '加载失败', f'日志数据加载失败: {e}')
            self.reject()
    
    def handle_save(self):
        """处理保存日志"""
        title = self.title_edit.text().strip()
        content = self.content_edit.toPlainText().strip()
        category = self.category_edit.text().strip()
        tags = self.tags_edit.text().strip()
        
        # 基本验证
        if not title or not content:
            QMessageBox.warning(self, '输入错误', '请填写标题和内容')
            return
            
        if len(title) > 120:
            QMessageBox.warning(self, '输入错误', '标题长度不能超过120个字符')
            return
            
        # 准备数据
        data = {
            'title': title,
            'content': content,
            'category': category,
            'tags': tags
        }
        
        try:
            if self.mode == 'create':
                response = self.api_client.session.post(f'{self.api_client.base_url}/logs/create', json=data)
            else:
                response = self.api_client.session.put(f'{self.api_client.base_url}/logs/{self.log_id}/edit', json=data)
                
            response.raise_for_status()
            
            QMessageBox.information(self, '保存成功', '日志已成功保存')
            self.accept()
            
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '保存失败', f'日志保存失败: {e}')
