import pytest
import json
from app import app, ai_bot

@pytest.fixture
def client():
    """Crear cliente de prueba de Flask"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    """Verificar que la página principal carga correctamente"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'CI/CD Pipeline Demo' in response.data
    assert b'Pilataxi' in response.data

def test_health_endpoint(client):
    """Verificar el endpoint de salud"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'
    assert data['version'] == '1.0.5'

def test_chat_endpoint_success(client):
    """Verificar que el endpoint de chat responde correctamente"""
    response = client.post('/api/chat',
                          data=json.dumps({'message': 'Hola'}),
                          content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    assert len(data['response']) > 0

def test_chat_endpoint_empty_message(client):
    """Verificar manejo de mensajes vacíos"""
    response = client.post('/api/chat',
                          data=json.dumps({'message': ''}),
                          content_type='application/json')
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data

def test_chat_endpoint_no_message(client):
    """Verificar manejo cuando no se envía mensaje"""
    response = client.post('/api/chat',
                          data=json.dumps({}),
                          content_type='application/json')
    assert response.status_code == 400

def test_ai_saludo():
    """Verificar respuestas de saludo de la IA"""
    response = ai_bot.get_response("Hola")
    assert len(response) > 0
    assert isinstance(response, str)

def test_ai_cicd():
    """Verificar respuestas sobre CI/CD"""
    response = ai_bot.get_response("¿Qué es CI/CD?")
    assert len(response) > 0
    assert isinstance(response, str)

def test_ai_docker():
    """Verificar respuestas sobre Docker"""
    response = ai_bot.get_response("Háblame sobre Docker")
    assert len(response) > 0
    assert isinstance(response, str)

def test_ai_default():
    """Verificar respuesta por defecto"""
    response = ai_bot.get_response("Pregunta aleatoria sin palabras clave")
    assert len(response) > 0
    assert isinstance(response, str)
