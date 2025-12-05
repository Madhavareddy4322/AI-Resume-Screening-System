from django.db import models


class Job(models.Model):
    title = models.CharField(max_length=255)
    jd_text = models.TextField()
    created_by = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ResumeRecord(models.Model):
    CATEGORY_CHOICES = [
        ('STRONG', 'Strong'),
        ('AVERAGE', 'Average'),
        ('WEAK', 'Weak'),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='resumes')
    candidate_name = models.CharField(max_length=255, blank=True, null=True)
    candidate_email = models.EmailField(blank=True, null=True)
    resume_file = models.FileField(upload_to='resumes/')
    score = models.FloatField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate_name or 'Unknown'} - {self.job.title}"


class SkillMatch(models.Model):
    resume_record = models.ForeignKey(
        ResumeRecord,
        on_delete=models.CASCADE,
        related_name='skill_matches'
    )
    skill = models.CharField(max_length=100)
    frequency = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.skill} ({self.frequency})"
