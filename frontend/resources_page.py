from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QLineEdit, QPushButton, QMessageBox, QFormLayout,
                            QSpacerItem, QSizePolicy, QTableWidget, QTableWidgetItem,
                            QFileDialog, QDialog, QComboBox, QCalendarWidget, QSplitter,
                            QHeaderView, QTextEdit, QProgressBar, QFrame)
from PyQt5.QtGui import QFont, QIcon, QPixmap, QImageReader
from PyQt5.QtCore import Qt, pyqtSignal, QDate, QThread, pyqtSlot, QFileInfo
import requests
import os
import math

class ResourcesPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api_client = parent.login_page.api_client
        self.initUI()
        self.load_resources()
    
    def initUI(self):
        # 创建主布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)
        
        # 创建顶部布局（标题和操作按钮）
        top_layout = QHBoxLayout()
        
        # 标题
        title_label = QLabel('资源管理')
        title_label.setFont(QFont('Arial', 20, QFont.Bold))
        top_layout.addWidget(title_label)
        
        # 搜索框
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText('搜索资源...')
        self.search_edit.setFont(QFont('Arial', 12))
        self.search_edit.setFixedWidth(300)
        self.search_edit.textChanged.connect(self.load_resources)
        top_layout.addWidget(self.search_edit)
        
        # 占位符
        top_layout.addStretch()
        
        # 上传资源按钮
        self.upload_resource_button = QPushButton('上传资源')
        self.upload_resource_button.setFont(QFont('Arial', 12))
        self.upload_resource_button.setFixedHeight(35)
        self.upload_resource_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.upload_resource_button.clicked.connect(self.show_upload_dialog)
        top_layout.addWidget(self.upload_resource_button)
        
        main_layout.addLayout(top_layout)
        
        # 创建资源列表
        self.resources_table = QTableWidget()
        self.resources_table.setColumnCount(5)
        self.resources_table.setHorizontalHeaderLabels(['名称', '类型', '大小', '上传时间', '状态'])
        self.resources_table.horizontalHeader().setStretchLastSection(True)
        self.resources_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.resources_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.resources_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.resources_table.doubleClicked.connect(self.show_resource_preview)
        main_layout.addWidget(self.resources_table)
        
        # 创建底部布局（操作按钮）
        bottom_layout = QHBoxLayout()
        
        # 激活按钮
        self.activate_button = QPushButton('激活')
        self.activate_button.setFont(QFont('Arial', 12))
        self.activate_button.setFixedHeight(35)
        self.activate_button.setStyleSheet('background-color: #2196F3; color: white; border: none; border-radius: 5px;')
        self.activate_button.clicked.connect(self.handle_activate_resource)
        bottom_layout.addWidget(self.activate_button)
        
        # 删除按钮
        self.delete_button = QPushButton('删除')
        self.delete_button.setFont(QFont('Arial', 12))
        self.delete_button.setFixedHeight(35)
        self.delete_button.setStyleSheet('background-color: #F44336; color: white; border: none; border-radius: 5px;')
        self.delete_button.clicked.connect(self.handle_delete_resource)
        bottom_layout.addWidget(self.delete_button)
        
        # 刷新按钮
        self.refresh_button = QPushButton('刷新')
        self.refresh_button.setFont(QFont('Arial', 12))
        self.refresh_button.setFixedHeight(35)
        self.refresh_button.setStyleSheet('background-color: #9E9E9E; color: white; border: none; border-radius: 5px;')
        self.refresh_button.clicked.connect(self.load_resources)
        bottom_layout.addWidget(self.refresh_button)
        
        main_layout.addLayout(bottom_layout)
        
        # 设置布局
        self.setLayout(main_layout)
    
    def load_resources(self):
        """加载资源列表"""
        if not self.api_client.is_authenticated():
            return
            
        try:
            search_query = self.search_edit.text().strip()
            url = f'{self.api_client.base_url}/resources'
            
            if search_query:
                url = f'{url}?q={search_query}'
                
            response = self.api_client.session.get(url)
            response.raise_for_status()
            
            resources = response.json()
            
            # 更新表格
            self.resources_table.setRowCount(len(resources))
            
            for row, resource in enumerate(resources):
                name_item = QTableWidgetItem(resource['name'])
                type_item = QTableWidgetItem(resource['type'])
                size_item = QTableWidgetItem(self.format_file_size(resource['size']))
                upload_time_item = QTableWidgetItem(resource['upload_time'].split('T')[0])
                
                # 状态显示
                status_item = QTableWidgetItem()
                if resource['is_active']:
                    status_item.setText('已激活')
                    status_item.setForeground(Qt.green)
                else:
                    status_item.setText('未激活')
                    status_item.setForeground(Qt.gray)
                
                self.resources_table.setItem(row, 0, name_item)
                self.resources_table.setItem(row, 1, type_item)
                self.resources_table.setItem(row, 2, size_item)
                self.resources_table.setItem(row, 3, upload_time_item)
                self.resources_table.setItem(row, 4, status_item)
                
                # 存储资源ID
                self.resources_table.setVerticalHeaderItem(row, QTableWidgetItem(str(resource['id'])))
                
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '加载失败', f'资源加载失败: {e}')
    
    def format_file_size(self, size_bytes):
        """格式化文件大小为人类可读格式"""
        if size_bytes == 0:
            return "0 Bytes"
            
        size_names = ["Bytes", "KB", "MB", "GB", "TB"]
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_names[i]}"
    
    def show_resource_preview(self, index):
        """显示资源预览"""
        resource_id = int(self.resources_table.verticalHeaderItem(index.row()).text())
        resource_name = self.resources_table.item(index.row(), 0).text()
        resource_type = self.resources_table.item(index.row(), 1).text()
        
        try:
            # 获取资源内容
            response = self.api_client.session.get(f'{self.api_client.base_url}/resources/{resource_id}/download', stream=True)
            response.raise_for_status()
            
            # 创建临时文件
            import tempfile
            temp_dir = tempfile.gettempdir()
            temp_file_path = os.path.join(temp_dir, resource_name)
            
            # 保存文件到临时目录
            with open(temp_file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            # 创建预览对话框
            preview_dialog = QDialog(self)
            preview_dialog.setWindowTitle(f'预览: {resource_name}')
            preview_dialog.setGeometry(200, 200, 800, 600)
            
            layout = QVBoxLayout()
            
            # 判断文件类型并显示相应的预览
            if resource_type.startswith('image/'):
                # 图片预览
                pixmap = QPixmap(temp_file_path)
                if not pixmap.isNull():
                    image_label = QLabel()
                    image_label.setPixmap(pixmap.scaled(800, 600, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                    image_label.setAlignment(Qt.AlignCenter)
                    layout.addWidget(image_label)
                else:
                    layout.addWidget(QLabel('无法预览该图片'))
            elif resource_type in ['application/pdf']:
                # PDF预览（需要PyQt5.QtWebEngineWidgets）
                try:
                    from PyQt5.QtWebEngineWidgets import QWebEngineView
                    web_view = QWebEngineView()
                    web_view.load(QUrl.fromLocalFile(temp_file_path))
                    layout.addWidget(web_view)
                except ImportError:
                    layout.addWidget(QLabel('无法预览PDF文件，请安装PyQt5.QtWebEngineWidgets'))
            else:
                # 其他类型文件显示信息
                info_layout = QFormLayout()
                info_layout.addRow('文件名:', QLabel(resource_name))
                info_layout.addRow('文件类型:', QLabel(resource_type))
                info_layout.addRow('文件大小:', self.resources_table.item(index.row(), 2))
                info_layout.addRow('上传时间:', self.resources_table.item(index.row(), 3))
                layout.addLayout(info_layout)
            
            # 关闭按钮
            close_button = QPushButton('关闭')
            close_button.setFont(QFont('Arial', 12))
            close_button.setFixedHeight(35)
            close_button.clicked.connect(lambda: self.handle_close_preview(preview_dialog, temp_file_path))
            layout.addWidget(close_button)
            
            preview_dialog.setLayout(layout)
            preview_dialog.exec_()
            
        except requests.exceptions.RequestException as e:
            QMessageBox.warning(self, '预览失败', f'资源预览失败: {e}')
    
    def handle_close_preview(self, dialog, temp_file_path):
        """处理关闭预览并删除临时文件"""
        dialog.close()
        try:
            os.remove(temp_file_path)
        except OSError:
            pass
    
    def show_upload_dialog(self):
        """显示上传资源对话框"""
        dialog = ResourceUploadDialog(self, self.api_client)
        if dialog.exec_():
            self.load_resources()
    
    def handle_activate_resource(self):
        """处理激活资源"""
        selected_row = self.resources_table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, '操作提示', '请先选择一个资源')
            return
            
        resource_id = int(self.resources_table.verticalHeaderItem(selected_row).text())
        resource_name = self.resources_table.item(selected_row, 0).text()
        current_status = self.resources_table.item(selected_row, 4).text()
        
        # 如果资源已经激活，则提示用户
        if current_status == '已激活':
            QMessageBox.information(self, '操作提示', f'资源"{resource_name}"已经是激活状态')
            return
            
        reply = QMessageBox.question(self, '确认激活', f'确定要激活资源"{resource_name}"吗？',
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                response = self.api_client.session.post(f'{self.api_client.base_url}/resources/{resource_id}/activate')
                response.raise_for_status()
                
                QMessageBox.information(self, '激活成功', '资源已成功激活')
                self.load_resources()
                
            except requests.exceptions.RequestException as e:
                QMessageBox.warning(self, '激活失败', f'资源激活失败: {e}')
    
    def handle_delete_resource(self):
        """处理删除资源"""
        selected_row = self.resources_table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, '操作提示', '请先选择一个资源')
            return
            
        resource_id = int(self.resources_table.verticalHeaderItem(selected_row).text())
        resource_name = self.resources_table.item(selected_row, 0).text()
        
        reply = QMessageBox.question(self, '确认删除', f'确定要删除资源"{resource_name}"吗？',
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                response = self.api_client.session.delete(f'{self.api_client.base_url}/resources/{resource_id}')
                response.raise_for_status()
                
                QMessageBox.information(self, '删除成功', '资源已成功删除')
                self.load_resources()
                
            except requests.exceptions.RequestException as e:
                QMessageBox.warning(self, '删除失败', f'资源删除失败: {e}')

class ResourceUploadDialog(QDialog):
    def __init__(self, parent=None, api_client=None):
        super().__init__(parent)
        self.api_client = api_client
        self.file_path = None
        self.upload_thread = None
        self.setWindowTitle('上传资源')
        self.initUI()
    
    def initUI(self):
        # 创建布局
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)
        
        # 创建表单布局
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # 资源名称
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText('请输入资源名称')
        self.name_edit.setFont(QFont('Arial', 12))
        self.name_edit.setFixedHeight(40)
        form_layout.addRow('资源名称:', self.name_edit)
        
        # 资源类型
        self.type_combo = QComboBox()
        self.type_combo.setFont(QFont('Arial', 12))
        self.type_combo.setFixedHeight(40)
        self.type_combo.addItems(['皮肤', '人物模型', '场景', '音效', '其他'])
        form_layout.addRow('资源类型:', self.type_combo)
        
        # 描述
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText('请输入资源描述')
        self.description_edit.setFont(QFont('Arial', 12))
        self.description_edit.setFixedHeight(100)
        form_layout.addRow('资源描述:', self.description_edit)
        
        # 文件选择
        file_layout = QHBoxLayout()
        
        self.file_path_edit = QLineEdit()
        self.file_path_edit.setReadOnly(True)
        self.file_path_edit.setFont(QFont('Arial', 12))
        self.file_path_edit.setFixedHeight(40)
        file_layout.addWidget(self.file_path_edit)
        
        self.browse_button = QPushButton('浏览')
        self.browse_button.setFont(QFont('Arial', 12))
        self.browse_button.setFixedHeight(40)
        self.browse_button.setFixedWidth(100)
        self.browse_button.setStyleSheet('background-color: #2196F3; color: white; border: none; border-radius: 5px;')
        self.browse_button.clicked.connect(self.handle_browse_file)
        file_layout.addWidget(self.browse_button)
        
        form_layout.addRow('选择文件:', file_layout)
        
        main_layout.addLayout(form_layout)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        main_layout.addWidget(self.progress_bar)
        
        # 创建按钮布局
        button_layout = QHBoxLayout()
        
        # 上传按钮
        self.upload_button = QPushButton('上传')
        self.upload_button.setFont(QFont('Arial', 12))
        self.upload_button.setFixedHeight(35)
        self.upload_button.setStyleSheet('background-color: #4CAF50; color: white; border: none; border-radius: 5px;')
        self.upload_button.clicked.connect(self.handle_upload)
        button_layout.addWidget(self.upload_button)
        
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
    
    def handle_browse_file(self):
        """处理浏览文件"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, '选择资源文件', '', '所有文件 (*);;图片文件 (*.png *.jpg *.jpeg);;模型文件 (*.obj *.fbx);;音频文件 (*.mp3 *.wav)')
            
        if file_path:
            self.file_path = file_path
            self.file_path_edit.setText(file_path)
            
            # 自动填充资源名称
            if not self.name_edit.text():
                file_info = QFileInfo(file_path)
                self.name_edit.setText(file_info.baseName())
    
    def handle_upload(self):
        """处理上传资源"""
        name = self.name_edit.text().strip()
        resource_type = self.type_combo.currentText()
        description = self.description_edit.toPlainText().strip()
        
        # 基本验证
        if not name:
            QMessageBox.warning(self, '输入错误', '请填写资源名称')
            return
            
        if not self.file_path:
            QMessageBox.warning(self, '输入错误', '请选择资源文件')
            return
            
        # 检查文件大小
        max_file_size = 10 * 1024 * 1024  # 10MB
        file_size = os.path.getsize(self.file_path)
        
        if file_size > max_file_size:
            QMessageBox.warning(self, '文件过大', f'文件大小不能超过10MB，当前文件大小为{self.format_file_size(file_size)}')
            return
            
        # 检查文件类型
        allowed_types = [
            ('image/png', '.png'),
            ('image/jpeg', '.jpg'),
            ('image/jpeg', '.jpeg'),
            ('model/obj', '.obj'),
            ('model/fbx', '.fbx'),
            ('audio/mpeg', '.mp3'),
            ('audio/wav', '.wav')
        ]
        
        file_ext = os.path.splitext(self.file_path)[1].lower()
        file_type = None
        
        for mime_type, ext in allowed_types:
            if file_ext == ext:
                file_type = mime_type
                break
                
        if not file_type:
            QMessageBox.warning(self, '文件类型不支持', '不支持的文件类型，请选择正确的资源文件')
            return
            
        # 开始上传
        self.progress_bar.setVisible(True)
        self.upload_button.setEnabled(False)
        self.browse_button.setEnabled(False)
        
        # 创建上传线程
        self.upload_thread = ResourceUploadThread(self.api_client, self.file_path, name, resource_type, description, file_type)
        self.upload_thread.progress_updated.connect(self.update_progress)
        self.upload_thread.upload_finished.connect(self.handle_upload_finished)
        self.upload_thread.start()
    
    def format_file_size(self, size_bytes):
        """格式化文件大小为人类可读格式"""
        if size_bytes == 0:
            return "0 Bytes"
            
        size_names = ["Bytes", "KB", "MB", "GB", "TB"]
        i = int(math.floor(math.log(size_bytes, 1024)))
        p = math.pow(1024, i)
        s = round(size_bytes / p, 2)
        return f"{s} {size_names[i]}"
    
    @pyqtSlot(int)
    def update_progress(self, progress):
        """更新上传进度"""
        self.progress_bar.setValue(progress)
    
    @pyqtSlot(bool, str)
    def handle_upload_finished(self, success, message):
        """处理上传完成"""
        self.progress_bar.setVisible(False)
        self.upload_button.setEnabled(True)
        self.browse_button.setEnabled(True)
        
        if success:
            QMessageBox.information(self, '上传成功', message)
            self.accept()
        else:
            QMessageBox.warning(self, '上传失败', message)

class ResourceUploadThread(QThread):
    progress_updated = pyqtSignal(int)
    upload_finished = pyqtSignal(bool, str)
    
    def __init__(self, api_client, file_path, name, resource_type, description, file_type):
        super().__init__()
        self.api_client = api_client
        self.file_path = file_path
        self.name = name
        self.resource_type = resource_type
        self.description = description
        self.file_type = file_type
    
    def run(self):
        """线程运行函数"""
        try:
            # 读取文件内容
            with open(self.file_path, 'rb') as f:
                file_content = f.read()
                
            # 准备数据
            files = {
                'file': (os.path.basename(self.file_path), file_content, self.file_type)
            }
            
            data = {
                'name': self.name,
                'type': self.resource_type,
                'description': self.description
            }
            
            # 发送上传请求
            response = self.api_client.session.post(f'{self.api_client.base_url}/resources/upload',
                                                  data=data, files=files, stream=True)
            
            # 检查响应状态
            response.raise_for_status()
            
            # 获取文件大小
            file_size = len(file_content)
            
            # 处理上传进度
            if response.headers.get('Content-Length'):
                total_size = int(response.headers.get('Content-Length'))
                bytes_uploaded = 0
                
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        bytes_uploaded += len(chunk)
                        progress = int((bytes_uploaded / total_size) * 100)
                        self.progress_updated.emit(progress)
            else:
                # 无法获取内容长度时，直接显示100%
                self.progress_updated.emit(100)
                
            # 解析响应
            result = response.json()
            
            if result.get('success'):
                self.upload_finished.emit(True, '资源上传成功')
            else:
                self.upload_finished.emit(False, f'资源上传失败: {result.get("message", "未知错误")}')
                
        except requests.exceptions.RequestException as e:
            self.upload_finished.emit(False, f'资源上传失败: {e}')
        except Exception as e:
            self.upload_finished.emit(False, f'资源上传失败: {str(e)}')
