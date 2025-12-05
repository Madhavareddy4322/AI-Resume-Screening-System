from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
import csv

from .forms import ResumeUploadForm
from .models import Job, ResumeRecord, SkillMatch
from .utils.resume_model import evaluate_resume


def upload_resume_view(request):
    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            jd_text = form.cleaned_data['jd_text']
            job = form.cleaned_data.get('job')
            job_title = form.cleaned_data.get('job_title')
            candidate_name = form.cleaned_data.get('candidate_name')
            candidate_email = form.cleaned_data.get('candidate_email')
            resume_file = form.cleaned_data['resume_file']

            # If no existing job selected → create one
            if not job:
                job = Job.objects.create(
                    title=job_title or "Untitled Job",
                    jd_text=jd_text,
                    created_by=candidate_email or "Unknown"
                )

            # Evaluate resume (NLP logic)
            result = evaluate_resume(jd_text, resume_file)

            # Save main resume record
            resume_record = ResumeRecord.objects.create(
                job=job,
                candidate_name=candidate_name,
                candidate_email=candidate_email,
                resume_file=resume_file,
                score=result['score_0_100'],
                category=result['category']
            )

            # Save matched skills
            for skill, freq in result['matched_skills']:
                SkillMatch.objects.create(
                    resume_record=resume_record,
                    skill=skill,
                    frequency=freq
                )

            context = {
                "resume_record": resume_record,
                "result": result,
            }
            return render(request, "screening/result.html", context)
    else:
        form = ResumeUploadForm()

    return render(request, "screening/upload_resume.html", {"form": form})


def job_resume_list_view(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    resumes = job.resumes.order_by('-score')
    return render(request, "screening/job_resumes.html", {
        "job": job,
        "resumes": resumes
    })


def export_job_resumes_csv(request, job_id):
    """
    Export all resumes for a job as CSV:
    Columns: Candidate Name, Email, Score, Category, Uploaded At
    """
    job = get_object_or_404(Job, id=job_id)
    resumes = job.resumes.order_by('-score')

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="job_{job.id}_resumes.csv"'

    writer = csv.writer(response)
    writer.writerow(['Candidate Name', 'Email', 'Score', 'Category', 'Uploaded At'])

    for r in resumes:
        writer.writerow([
            r.candidate_name or '',
            r.candidate_email or '',
            r.score,
            r.get_category_display(),
            r.uploaded_at.isoformat(),
        ])

    return response
