from rest_framework import serializers
from .models import Organization, Employee, Role


class RoleSerializer(serializers.ModelSerializer):

    class Meta:
        model = Role
        fields = '__all__'


class OrganizationSerializer(serializers.ModelSerializer):
    employees = serializers.SerializerMethodField()

    class Meta:
        model = Organization
        fields = '__all__'

    def get_employees(self, obj):
        employees = obj.employees.all()
        return [
            {
                "emp_id": emp.emp_id,
                "emp_name": emp.emp_name,
                "email": emp.email,
                "contact": emp.contact
            }
            for emp in employees
        ]


class EmployeeSerializer(serializers.ModelSerializer):
    org = serializers.PrimaryKeyRelatedField(
        queryset=Organization.objects.all(),
        write_only=True
    )

    role = serializers.PrimaryKeyRelatedField(
        queryset=Role.objects.all(),
        write_only=True
    )

    # Show full details in response
    org_details = OrganizationSerializer(source="org", read_only=True)
    role_details = RoleSerializer(source="role", read_only=True)

    class Meta:
        model = Employee
        fields = '__all__'