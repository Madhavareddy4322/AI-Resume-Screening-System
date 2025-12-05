from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_resume_view, name='upload_resume'),
    path('job/<int:job_id>/resumes/', views.job_resume_list_view, name='job_resumes'),
    path('job/<int:job_id>/export/', views.export_job_resumes_csv, name='job_resumes_export'),
]
