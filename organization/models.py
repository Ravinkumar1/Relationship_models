from django.db import models

class Organization(models.Model):
    org_id = models.AutoField(primary_key=True)
    org_name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)

    class Meta:
        db_table = 'organization'

    def __str__(self):
        return self.org_name


class Role(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=100)

    class Meta:
        db_table = 'role'

    def __str__(self):
        return self.role_name


class Employee(models.Model):
    emp_id = models.AutoField(primary_key=True)
    emp_name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)

    org = models.ForeignKey(Organization, on_delete=models.CASCADE,related_name='employees')
    role = models.ForeignKey(Role, on_delete=models.CASCADE,related_name='employees')

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return self.emp_name

