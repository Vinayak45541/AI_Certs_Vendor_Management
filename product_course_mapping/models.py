from django.db import models
from common.models import BaseModel
from product.models import Product
from course.models import Course


class ProductCourseMapping(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('product', 'course')

    def __str__(self):
        return f"{self.product} -> {self.course}"