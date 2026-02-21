from rest_framework.routers import DefaultRouter
from courses.views import CourseViewSet,EnrollmentsViewSet

router=DefaultRouter()
router.register(r'Course',CourseViewSet)
router.register(r'Enrollment',EnrollmentsViewSet)
urlpatterns = router.urls