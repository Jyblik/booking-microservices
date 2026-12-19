from rest_framework.routers import DefaultRouter

from .views import ServVeiw

router = DefaultRouter()
router.register(r"services", ServVeiw, basename="services")

urlpatterns = router.urls
