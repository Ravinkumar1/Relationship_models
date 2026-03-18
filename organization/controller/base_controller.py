from django.urls import path
from ..controller.organization_controller import *

urlpatterns = [

    path('organization/', organization_api),
    path('organization/<int:org_id>/', organization_details),
    path('role/', role_api),

    path('employee/', employee_api),
    path('employee/<int:emp_id>/', employee_detail),

]