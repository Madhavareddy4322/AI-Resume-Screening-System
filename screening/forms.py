from django import forms
from .models import Job


class ResumeUploadForm(forms.Form):
    # Existing job (optional) – dropdown from DB
    job = forms.ModelChoiceField(
        queryset=Job.objects.all(),
        required=False,
        label="Select Existing Job (optional)"
    )

    # For creating a new job if not selected from dropdown
    job_title = forms.CharField(
        max_length=255,
        required=False,
        label="Job Title (if creating new job)"
    )

    jd_text = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 6}),
        required=True,
        label="Job Description"
    )

    candidate_name = forms.CharField(
        max_length=255,
        required=False,
        label="Candidate Name"
    )

    candidate_email = forms.EmailField(
        required=False,
        label="Candidate Email"
    )

    resume_file = forms.FileField(
        label="Upload Resume (PDF)"
    )

    def clean(self):
        cleaned = super().clean()
        jd_text = cleaned.get("jd_text")

        if not jd_text or not jd_text.strip():
            raise forms.ValidationError("Job description is required.")

        return cleaned
