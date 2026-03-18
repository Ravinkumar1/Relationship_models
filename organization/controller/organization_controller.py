from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from ..serializers import *
from ..service.organization_service import *


@api_view(['POST', 'GET'])
def organization_api(request):
    service = OrganizationService()

    if request.method == 'POST':
        serializer = OrganizationSerializer(data=request.data)
        if serializer.is_valid():
            org = service.create_org(serializer.validated_data)
            return Response({"org_id": org}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'GET':
        orgs = service.get_all_org()
        serializer = OrganizationSerializer(orgs, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(['GET'])
def organization_details(request,org_id):
    org = OrganizationService.get_org(org_id)
    serializer = OrganizationSerializer(org)
    return Response(serializer.data,status=status.HTTP_200_OK)



@api_view(['POST', 'GET'])
def role_api(request):
    service = RoleService()

    if request.method == 'POST':
        serializer = RoleSerializer(data=request.data)
        if serializer.is_valid():
            role = service.create_role(serializer.validated_data)
            return Response({"role_id": role}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'GET':
        roles = service.get_all_roles()
        serializer = RoleSerializer(roles, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['POST', 'GET'])
def employee_api(request):
    service = EmployeeService()

    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            emp = service.create_employee(serializer.validated_data)
            return Response({"emp_id": emp}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'GET':
        employees = service.get_all_employees()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['GET', 'PUT', 'DELETE'])
def employee_detail(request, emp_id):
    service = EmployeeService()

    if request.method == 'GET':
        emp = service.get_employee(emp_id)
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data,status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        emp = service.update_employee(emp_id, request.data)
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data,status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        service.delete_employee(emp_id)
        return Response({"message": "Employee deleted"}, status=status.HTTP_204_NO_CONTENT)