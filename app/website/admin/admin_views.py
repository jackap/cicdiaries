from flask_login import UserMixin, current_user
from flask_admin.contrib.sqla import ModelView
from flask_admin import AdminIndexView,expose
from flask_admin.form import SecureForm


class User(UserMixin):

    def __init__(self, id):
        self.id = id


class NewsView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated

    form_base_class = SecureForm  # CSRF token on create, edit and delete
    edit_template = 'admin/edit.html'
    create_template = 'admin/create.html'


class BlogView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated

    form_base_class = SecureForm  # CSRF token on create, edit and delete

    # Set by the database; an empty field in the form fails validation
    form_excluded_columns = ['created_at']
    edit_template = 'admin/edit.html'
    create_template = 'admin/create.html'


class MyAdminIndexView(AdminIndexView):
    def is_accessible(self):
        return current_user.is_authenticated
    
    #edit_template = 'admin/edit.html'
    #create_template = 'admin/create.html'
    base_template="admin/clayout.html"
