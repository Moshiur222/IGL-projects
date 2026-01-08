from django.db import models
from django.contrib.auth.models import Group

def create_roles():
    roles = ['Admin', 'Staff', 'Candidate']
    for r in roles:
        Group.objects.get_or_create(name=r)

create_roles()
