from flask import Flask, render_template, redirect, url_for, flash, request, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Work
from forms import RegisterForm, LoginForm, UploadForm
from formatter import format_work
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///platform.db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 最大16MB

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = '请先登录'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ========== 路由 ==========

@app.route('/')
def index():
    works = Work.query.order_by(Work.created_at.desc()).limit(12).all()
    return render_template('index.html', works=works)


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('注册成功！请登录', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('index'))
        flash('邮箱或密码错误', 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))


@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    form = UploadForm()
    if form.validate_on_submit():
        content = form.content.data
        work_type = form.work_type.data
        formatted = format_work(content, work_type)

        work = Work(
            title=form.title.data,
            work_type=work_type,
            original_content=content,
            formatted_content=formatted,
            author_id=current_user.id
        )
        db.session.add(work)
        db.session.commit()
        flash('作品上传成功！', 'success')
        return redirect(url_for('work_detail', work_id=work.id))
    return render_template('upload.html', form=form)


@app.route('/work/<int:work_id>')
def work_detail(work_id):
    work = Work.query.get_or_404(work_id)
    return render_template('work_detail.html', work=work)


@app.route('/my_works')
@login_required
def my_works():
    works = Work.query.filter_by(author_id=current_user.id).order_by(Work.created_at.desc()).all()
    return render_template('my_works.html', works=works)


@app.route('/delete/<int:work_id>')
@login_required
def delete_work(work_id):
    work = Work.query.get_or_404(work_id)
    if work.author_id != current_user.id:
        flash('无权限删除此作品', 'danger')
        return redirect(url_for('my_works'))
    db.session.delete(work)
    db.session.commit()
    flash('作品已删除', 'success')
    return redirect(url_for('my_works'))


@app.route('/browse')
def browse():
    work_type = request.args.get('type', 'all')
    page = request.args.get('page', 1, type=int)
    if work_type == 'all':
        works = Work.query.order_by(Work.created_at.desc()).paginate(page=page, per_page=9)
    else:
        works = Work.query.filter_by(work_type=work_type).order_by(Work.created_at.desc()).paginate(page=page,
                                                                                                    per_page=9)
    return render_template('browse.html', works=works, current_type=work_type)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)