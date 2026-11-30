# 4.4/test_profile.py

# НЕТ ИМПОРТОВ ИЗ conftest.py


def test_profile_page_for_admin(admin_user):
    """
    Проверяет, что у пользователя, полученного из фикстуры,
    есть доступ к администраторским настройкам профиля.
    """
    assert admin_user.name == "Admin"
    assert admin_user.is_admin()