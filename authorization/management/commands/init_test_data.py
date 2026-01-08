"""
Команда для инициализации тестовых данных в БД.
Заполняет таблицы ролей, бизнес-элементов и правил доступа.
"""
from django.core.management.base import BaseCommand
from authorization.models import Role, BusinessElement, AccessRoleRule, UserRole
from authentication.models import User


class Command(BaseCommand):
    help = 'Инициализирует тестовые данные для системы авторизации'

    def handle(self, *args, **options):
        self.stdout.write('Создание тестовых данных...')
        
        # Создаем роли
        admin_role, _ = Role.objects.get_or_create(
            name='admin',
            defaults={'description': 'Администратор системы - полный доступ ко всем ресурсам'}
        )
        
        manager_role, _ = Role.objects.get_or_create(
            name='manager',
            defaults={'description': 'Менеджер - может управлять товарами, заказами и магазинами'}
        )
        
        user_role, _ = Role.objects.get_or_create(
            name='user',
            defaults={'description': 'Обычный пользователь - может работать только со своими объектами'}
        )
        
        self.stdout.write(self.style.SUCCESS(f'Созданы роли: {admin_role.name}, {manager_role.name}, {user_role.name}'))
        
        # Создаем бизнес-элементы
        elements_data = [
            ('users', 'Пользователи системы'),
            ('products', 'Товары'),
            ('orders', 'Заказы'),
            ('shops', 'Магазины'),
            ('roles', 'Роли'),
            ('business_elements', 'Бизнес-элементы'),
            ('access_rules', 'Правила доступа'),
            ('user_roles', 'Связи пользователь-роль'),
        ]
        
        created_elements = []
        for name, description in elements_data:
            element, created = BusinessElement.objects.get_or_create(
                name=name,
                defaults={'description': description}
            )
            created_elements.append(element)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Создан бизнес-элемент: {element.name}'))
        
        # Создаем правила доступа для админа (полный доступ ко всему)
        for element in created_elements:
            AccessRoleRule.objects.get_or_create(
                role=admin_role,
                element=element,
                defaults={
                    'read_permission': True,
                    'read_all_permission': True,
                    'create_permission': True,
                    'update_permission': True,
                    'update_all_permission': True,
                    'delete_permission': True,
                    'delete_all_permission': True,
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Созданы правила доступа для администратора'))
        
        # Создаем правила доступа для менеджера
        manager_elements = ['products', 'orders', 'shops']
        for element_name in manager_elements:
            element = BusinessElement.objects.get(name=element_name)
            AccessRoleRule.objects.get_or_create(
                role=manager_role,
                element=element,
                defaults={
                    'read_permission': True,
                    'read_all_permission': True,
                    'create_permission': True,
                    'update_permission': True,
                    'update_all_permission': True,
                    'delete_permission': True,
                    'delete_all_permission': True,
                }
            )
        
        # Менеджер может читать пользователей, но не изменять
        users_element = BusinessElement.objects.get(name='users')
        AccessRoleRule.objects.get_or_create(
            role=manager_role,
            element=users_element,
            defaults={
                'read_permission': True,
                'read_all_permission': True,
                'create_permission': False,
                'update_permission': False,
                'update_all_permission': False,
                'delete_permission': False,
                'delete_all_permission': False,
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Созданы правила доступа для менеджера'))
        
        # Создаем правила доступа для обычного пользователя (только свои объекты)
        user_elements = ['products', 'orders', 'shops']
        for element_name in user_elements:
            element = BusinessElement.objects.get(name=element_name)
            AccessRoleRule.objects.get_or_create(
                role=user_role,
                element=element,
                defaults={
                    'read_permission': True,
                    'read_all_permission': False,
                    'create_permission': True,
                    'update_permission': True,
                    'update_all_permission': False,
                    'delete_permission': True,
                    'delete_all_permission': False,
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Созданы правила доступа для обычного пользователя'))
        
        # Назначаем роль администратора первому суперпользователю, если он существует
        try:
            superuser = User.objects.filter(is_superuser=True).first()
            if superuser:
                UserRole.objects.get_or_create(
                    user=superuser,
                    role=admin_role
                )
                self.stdout.write(self.style.SUCCESS(f'Роль администратора назначена пользователю {superuser.email}'))
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Не удалось назначить роль администратора: {e}'))
        
        self.stdout.write(self.style.SUCCESS('\nТестовые данные успешно созданы!'))

