from rest_framework.routers import DefaultRouter
from submission.views import SubmissionViewSet
router=DefaultRouter()
router.register(r'Submission',SubmissionViewSet)
urlpatterns = router.urls