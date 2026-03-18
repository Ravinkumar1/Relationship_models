from organization.models import Organization, Employee, Role


class OrganizationService:

    @staticmethod
    def create_org(data):
        org = Organization.objects.create(
            org_name=data.get('org_name'),
            email=data.get('email'),
            contact=data.get('contact')
        )
        return org.org_id

    @staticmethod
    def get_all_org():
        orgs = Organization.objects.all()
        return list(orgs.values())
    @staticmethod
    def get_org(org_id):
        return Organization.objects.prefetch_related('employees').get(org_id=org_id)



class RoleService:

    @staticmethod
    def create_role(data):
        role = Role.objects.create(
            role_name=data.get('role_name')
        )
        return role.role_id

    @staticmethod
    def get_all_roles():
        roles = Role.objects.all()
        return list(roles.values())


class EmployeeService:

    @staticmethod
    def create_employee(data):
        emp = Employee.objects.create(
            emp_name=data.get('emp_name'),
            email=data.get('email'),
            contact=data.get('contact'),
            org=data.get('org'),
            role=data.get('role')
        )
        return emp.emp_id

    @staticmethod
    def get_all_employees():
        employees = Employee.objects.all()
        return employees

    @staticmethod
    def get_employee(emp_id):
        return Employee.objects.get(emp_id=emp_id)

    @staticmethod
    def update_employee(emp_id, data):
        Employee.objects.filter(emp_id=emp_id).update(
            emp_name=data.get('emp_name'),
            email=data.get('email'),
            contact=data.get('contact'),
            org=data.get('org'),
            role=data.get('role')
        )
        return Employee.objects.get(emp_id=emp_id)

    @staticmethod
    def delete_employee(emp_id):
        Employee.objects.filter(emp_id=emp_id).delete()