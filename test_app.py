import os
import sys
import pytest
import importlib
from app import app as flask_app

@pytest.fixture
def client():
    # إعداد التطبيق للاختبار
    flask_app.config['TESTING'] = True
    with flask_app.test_client() as client:
        yield client

# الاختبار 1: التأكد من أن الصفحة الرئيسية تعمل
def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200

# الاختبار 2: التأكد من صفحة الإضافة موجودة
def test_add_route(client):
    response = client.get('/ajouter')
    assert response.status_code in [200, 405]

# الاختبار 3: التأكد من صفحة الحذف موجودة
def test_delete_route(client):
    response = client.get('/supprimer')
    assert response.status_code in [200, 405]

# الاختبار 4: اختبار بسيط للتأكد من عمل الـ App
def test_app_instance():
    assert flask_app is not None
