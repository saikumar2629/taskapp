from django.contrib import admin
from django.urls import path, include

# TODO: Configure DRF router with EmployeeViewSet and TaskViewSet
# All API routes must be under /api/

urlpatterns = [
    path('admin/', admin.site.urls),
    # TODO: path('api/', include(router.urls)),
]
