from django.urls import path
from .import views

urlpatterns = [
    path('',views.homepage,name='homepage'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('student',views.student,name='student'),
    path('teacher',views.teacher,name='teacher'),
    path('add_teacher',views.add_teacher,name='add_teacher'),
    path('add_student',views.add_student,name='add_student'),
    path('login1',views.login1,name='login1'),
    path('admin',views.admin,name='admin'),
    path('adminv_view',views.admin_view,name='admin_view'),
    path('approvaldisaprove',views.approvaldisaprove,name='approvaldisaprove'),
    path('approve/<int:id>',views.approve,name='approve'),
    path('disapprove/<int:id>',views.disapprove,name='disapprove'),
    path('logout_view', views.logout_view, name='logout_view'),
    path('T_admin', views.T_admin, name='T_admin'),
    path('reset_password',views.reset_password,name='reset_password'),
    path('S_admin',views.S_admin,name='S_admin'),
]