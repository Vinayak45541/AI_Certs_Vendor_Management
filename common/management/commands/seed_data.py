from django.core.management.base import BaseCommand

from vendor.models import Vendor
from product.models import Product
from course.models import Course
from certification.models import Certification


class Command(BaseCommand):

    help = "Seed sample data"

    def handle(self, *args, **kwargs):

        Vendor.objects.create(
            name="AWS",
            code="AWS001",
            description="Cloud vendor"
        )

        Product.objects.create(
            name="AWS Cloud",
            code="PROD001"
        )

        Course.objects.create(
            name="AWS Practitioner Course",
            code="COURSE001"
        )

        Certification.objects.create(
            name="AWS Certified Cloud Practitioner",
            code="CERT001"
        )

        self.stdout.write(self.style.SUCCESS("Sample data created"))