from rest_framework.routers import DefaultRouter
from assignments.views import AssignmentViewSet

router=DefaultRouter()
router.register(r'Assignments',AssignmentViewSet)
urlpatterns = router.urls