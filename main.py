import os
import enum
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Integer, String, Text, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)

# create the app
app = Flask(__name__)
# setup a secret key, required by sessions - must be set in production
secret_key = os.environ.get("FLASK_SECRET_KEY")
if not secret_key:
    if os.environ.get("FLASK_ENV") == "production":
        raise ValueError("FLASK_SECRET_KEY environment variable must be set in production")
    app.secret_key = "dev-key-only-for-development"
else:
    app.secret_key = secret_key

# Initialize CSRF protection
csrf = CSRFProtect(app)
# configure the database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}
# initialize the app with the extension, flask-sqlalchemy >= 3.0.x
db.init_app(app)

# Define models directly in main.py to avoid circular imports
class TaskStatus(enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"


class Task(db.Model):
    __tablename__ = 'tasks'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    
    __table_args__ = (
        CheckConstraint("status IN ('pending', 'completed')", name='check_task_status'),
    )
    
    def __repr__(self):
        return f'<Task {self.title}>'
    
    @property
    def status_enum(self):
        return TaskStatus(self.status)
    
    @status_enum.setter
    def status_enum(self, value: TaskStatus):
        self.status = value.value

# Define WTForms
class TaskForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired(), Length(min=1, max=200)])
    description = TextAreaField('Description')
    status = SelectField('Status', choices=[('pending', 'Pending'), ('completed', 'Completed')], default='pending')
    submit = SubmitField('Save Task')

class DeleteForm(FlaskForm):
    submit = SubmitField('Delete Task')

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    """Display all tasks on the home page."""
    tasks = Task.query.all()
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['GET', 'POST'])
def add_task():
    """Add a new task."""
    form = TaskForm()
    if form.validate_on_submit():
        new_task = Task(
            title=form.title.data,
            description=form.description.data,
            status=form.status.data
        )
        
        try:
            db.session.add(new_task)
            db.session.commit()
            flash('Task added successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding task: {str(e)}', 'error')
    
    return render_template('add_task.html', form=form)


@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_task(id):
    """Update an existing task."""
    task = Task.query.get_or_404(id)
    form = TaskForm(obj=task)
    
    if form.validate_on_submit():
        task.title = form.title.data
        task.description = form.description.data
        task.status = form.status.data
        
        try:
            db.session.commit()
            flash('Task updated successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating task: {str(e)}', 'error')
    
    return render_template('edit_task.html', form=form, task=task)


@app.route('/delete/<int:id>', methods=['POST'])
def delete_task(id):
    """Delete a task."""
    form = DeleteForm()
    if form.validate_on_submit():
        task = Task.query.get_or_404(id)
        
        try:
            db.session.delete(task)
            db.session.commit()
            flash('Task deleted successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error deleting task: {str(e)}', 'error')
    
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Allow all hosts for Replit environment
    # Debug mode should be False in production
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)