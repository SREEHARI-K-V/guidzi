
from django.urls import path
from .import views

urlpatterns = [
    path('',views.home,name='home'),
    path('index/',views.index,name='index'),
    path('tindex/',views.tindex,name='tindex'),
    
    path('teacherlist/',views.teacherlist,name='teacherlist'),
    
    
    path('feedback/',views.feedback,name='feedback'),
    path('sfeedback/',views.sfeedback,name='sfeedback'),
    path('logout/',views.logout,name='logout'),

    #student
    path('student_reg/',views.student_reg,name='student_reg'),
    path('student_login/',views.student_login,name='student_login'),
    path('student_profile/',views.student_profile,name='student_profile'),
    path('student_update/',views.student_update,name='student_update'),
    path('proupdate/',views.proupdate,name='proupdate'),
    path('editprofile/',views.editprofile,name='editprofile'),
    
    path('resume/',views.resume,name='resume'),
    path('findjob/',views.findJob,name='findjob'),
    path('agency_jobs/',views.agency_jobs_view,name='agency_jobs'),
    path('deletejob/<int:id>/',views.deletejob,name='deletejob'),
    
    #teacher
    path('teacher_reg/',views.teacher_reg,name='teacher_reg'),
    path('teacher_login/',views.teacher_login,name='teacher_login'),
    path('teacher_profile/',views.teacher_profile,name='teacher_profile'),
    path('teacher_update/',views.teacher_update,name='teacher_update'),
    path('teacher_proupdate/',views.teacher_proupdate,name='teacher_proupdate'),
    path('note_form/', views.note_form, name='note_form'),
    path('online_class_form/', views.online_class_form, name='online_class_form'),
    path('jobs/', views.jobs, name='jobs'),
    path('apply_job/<int:job_id>/', views.apply_job, name='apply_job'),

    #admin
    path('admin_login/',views.admin_login,name='admin_login'),
    path('admin_panel/',views.admin_panel,name='admin_panel'),
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('delete_teacher/<int:id>/', views.delete_teacher, name='delete_teacher'),
    path('students/', views.student_list, name='student_list'),
    path('delete_student/<int:id>/', views.delete_student, name='delete_student'),
    path('notes_list/', views.notes_list, name='notes_list'),
    path('note/<int:note_id>/delete/', views.note_delete, name='note_delete'),
    path('online_class_list/', views.online_class_list, name='online_class_list'),
    path('online_class_list_student/', views.online_class_list_student, name='online_class_list_student'),
    path('online_class_delete/<int:pk>/', views.online_class_delete, name='online_class_delete'),
    path('agency_list/', views.agency_list, name='agency_list'),
    path('delete_agency/<int:agency_id>/', views.delete_agency, name='delete_agency'),
    
    #agency
    path('agency_reg/',views.agency_reg,name='agency_reg'),
    path('agency_login/',views.agency_login,name='agency_login'),
    path('agency_home/',views.agency_home,name='agency_home'),
    path('agency_profile/',views.agency_profile,name='agency_profile'),
    path('post_job/', views.post_job, name='post_job'),
    path('jobapplicationlist/', views.jobapplicationlist, name='jobapplicationlist'),
    path('job_application/update_status/<int:application_id>/', views.update_job_application_status, name='update_job_application_status'),
    
    path("generate/", views.generate_question, name="generate_question"),
    path("quiz/", views.take_quiz, name="take_quiz"),
    path("feedbackagency/",views.feedbackagency,name='feedbackagency'),
    path("student_forget_password/", views.student_forget_password, name="student_forget_password"),
    path("teacher_forget_password/", views.teacher_forget_password, name="teacher_forget_password"),
    path('agency_forget_password/',views.agency_forget_password,name='agency_forget_password'),
    
    
    
    path('staffverification/', views.adminstaffview, name='admin_staff_view'),
    path('update_verify_no/<int:teacher_id>/', views.update_verify_no, name='update_verify_no'),
    
    path('notes_list_students/',views.notes_list_students, name='notes_list_students'),
    
    path("generateresume/", views.profile_view, name="generateresume"),
    path("resume/<int:profile_id>/", views.resume_view, name="resume"),
    path('deleteresume/<int:id>/', views.deleteresume, name="deleteresume"),
    
    #chatbot
    path('process_question/', views.process_question, name='process_question'),
    path('chat/', views.chatbot, name='chat'),
    
]