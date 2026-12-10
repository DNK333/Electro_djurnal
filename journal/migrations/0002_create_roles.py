from django.db import migrations


ROLE_PERMISSIONS = {
    'Teacher': ('add_grade', 'change_grade', 'delete_grade', 'view_grade'),
    'Student': ('view_grade',),
}


def create_roles(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    ContentType = apps.get_model('contenttypes', 'ContentType')
    database = schema_editor.connection.alias

    content_type, _ = ContentType.objects.using(database).get_or_create(
        app_label='journal',
        model='grade',
    )
    names = {
        'add_grade': 'Добавлять оценку',
        'change_grade': 'Изменять оценку',
        'delete_grade': 'Удалять оценку',
        'view_grade': 'Просматривать оценку',
    }
    permissions = {}
    for codename, name in names.items():
        permissions[codename], _ = Permission.objects.using(database).get_or_create(
            content_type=content_type,
            codename=codename,
            defaults={'name': name},
        )

    for group_name, codenames in ROLE_PERMISSIONS.items():
        group, _ = Group.objects.using(database).get_or_create(name=group_name)
        group.permissions.set(permissions[codename] for codename in codenames)


def remove_roles(apps, schema_editor):
    Group = apps.get_model('auth', 'Group')
    Group.objects.using(schema_editor.connection.alias).filter(
        name__in=ROLE_PERMISSIONS,
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('journal', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_roles, remove_roles),
    ]