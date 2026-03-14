from django.db import models
from common.models import BaseModel
from course.models import Course
from certification.models import Certification


class CourseCertificationMapping(BaseModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE)

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('course', 'certification')

    def __str__(self):
        return f"{self.course} -> {self.certification}"