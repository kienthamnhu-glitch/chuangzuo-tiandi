from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo

class RegisterForm(FlaskForm):
    username = StringField('用户名', validators=[DataRequired(), Length(2, 20)])
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired(), Length(6, 20)])
    confirm = PasswordField('确认密码', validators=[EqualTo('password', message='两次密码不一致')])
    submit = SubmitField('注册')

class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    submit = SubmitField('登录')

class UploadForm(FlaskForm):
    title = StringField('作品标题', validators=[DataRequired(), Length(1, 100)])
    work_type = SelectField('作品类型', choices=[
        ('lyrics', '🎵 歌词'),
        ('novel', '📖 小说'),
        ('poem', '🌸 诗词')
    ])
    content = TextAreaField('作品内容', validators=[DataRequired(), Length(min=10)])
    submit = SubmitField('上传并排版')