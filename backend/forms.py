from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, ValidationError, Email, EqualTo, Length
from backend.models import User

class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    remember_me = BooleanField('记住我')
    submit = SubmitField('登录')

class RegistrationForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(min=2, max=64)])
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField(
        '确认密码', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('注册')

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('请使用其他用户名')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('请使用其他邮箱地址')

class ResetPasswordRequestForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    submit = SubmitField('请求重置密码')

class ResetPasswordForm(FlaskForm):
    password = PasswordField('新密码', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField(
        '确认新密码', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('重置密码')

class LogForm(FlaskForm):
    title = StringField('标题', validators=[DataRequired(), Length(max=120)])
    content = TextAreaField('内容', validators=[DataRequired()])
    category = StringField('分类', validators=[Length(max=64)])
    tags = StringField('标签', validators=[Length(max=128)])
    submit = SubmitField('保存')

class ResourceForm(FlaskForm):
    file = StringField('文件', validators=[DataRequired()])
    file_type = SelectField('类型', choices=[('skin', '皮肤'), ('model', '人物模型')], validators=[DataRequired()])
    description = StringField('描述', validators=[Length(max=256)])
    submit = SubmitField('上传')
