from flask import Flask, render_template_string, request, jsonify
import random

app = Flask(__name__)

# Simulación simple de IA - Chatbot de recomendaciones
class SimpleAI:
    def __init__(self):
        self.responses = {
            "saludo": [
                "¡Hola! ¿En qué puedo ayudarte hoy?",
                "¡Bienvenido! Estoy aquí para asistirte.",
                "¡Hola! Soy tu asistente virtual."
            ],
            "cicd": [
                "CI/CD es fundamental para automatizar el desarrollo de software.",
                "La integración continua ayuda a detectar errores tempranamente.",
                "El despliegue continuo permite entregas más rápidas y confiables."
            ],
            "docker": [
                "Docker facilita la contenedorización de aplicaciones.",
                "Los contenedores son portables y consistentes en cualquier entorno.",
                "Docker Swarm permite orquestar múltiples contenedores."
            ],
            "default": [
                "Interesante pregunta. Cuéntame más sobre eso.",
                "Estoy aquí para ayudarte con información sobre CI/CD y DevOps.",
                "¿Tienes alguna pregunta sobre integración o despliegue continuo?"
            ]
        }
    
    def get_response(self, message):
        message_lower = message.lower()
        
        if any(word in message_lower for word in ["hola", "hello", "hi", "buenas"]):
            return random.choice(self.responses["saludo"])
        elif any(word in message_lower for word in ["cicd", "ci/cd", "integración", "despliegue"]):
            return random.choice(self.responses["cicd"])
        elif any(word in message_lower for word in ["docker", "contenedor", "container"]):
            return random.choice(self.responses["docker"])
        else:
            return random.choice(self.responses["default"])

ai_bot = SimpleAI()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CI/CD Demo - Pilataxi</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 800px;
            width: 100%;
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        .info {
            padding: 30px;
            background: #f8f9fa;
        }
        .info-item {
            display: flex;
            align-items: center;
            margin: 15px 0;
            padding: 15px;
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .info-item .icon {
            font-size: 2em;
            margin-right: 15px;
        }
        .info-item .text {
            flex: 1;
        }
        .info-item strong {
            display: block;
            color: #667eea;
            margin-bottom: 5px;
        }
        .chat-section {
            padding: 30px;
            background: white;
        }
        .chat-title {
            font-size: 1.5em;
            color: #333;
            margin-bottom: 20px;
            text-align: center;
        }
        .chat-box {
            border: 2px solid #e0e0e0;
            border-radius: 15px;
            padding: 20px;
            height: 300px;
            overflow-y: auto;
            margin-bottom: 20px;
            background: #f8f9fa;
        }
        .message {
            margin: 10px 0;
            padding: 10px 15px;
            border-radius: 10px;
            max-width: 80%;
        }
        .user-message {
            background: #667eea;
            color: white;
            margin-left: auto;
            text-align: right;
        }
        .bot-message {
            background: #e0e0e0;
            color: #333;
        }
        .input-group {
            display: flex;
            gap: 10px;
        }
        input[type="text"] {
            flex: 1;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 1em;
        }
        button {
            padding: 15px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 1em;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button:hover {
            transform: translateY(-2px);
        }
        .version {
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 CI/CD Pipeline Demo</h1>
            <p>Examen Final - DevOps</p>
        </div>
        
        <div class="info">
            <div class="info-item">
                <div class="icon">👤</div>
                <div class="text">
                    <strong>Estudiante:</strong>
                    Pamela Pilataxi
                </div>
            </div>
            <div class="info-item">
                <div class="icon">🔧</div>
                <div class="text">
                    <strong>Tecnologías:</strong>
                    Flask, Docker, GitHub Actions, Docker Swarm
                </div>
            </div>
            <div class="info-item">
                <div class="icon">🌐</div>
                <div class="text">
                    <strong>Subdominio:</strong>
                    pilataxi.byronrm.com
                </div>
            </div>
            <div class="info-item">
                <div class="icon">📦</div>
                <div class="text">
                    <strong>Imagen:</strong>
                    ghcr.io/[tu-usuario]/pilataxi:1.0.5
                </div>
            </div>
        </div>

        <div class="chat-section">
            <h2 class="chat-title">💬 Chatbot con IA</h2>
            <div class="chat-box" id="chatBox">
                <div class="message bot-message">
                    ¡Hola! Soy un asistente virtual sobre CI/CD y DevOps. ¿En qué puedo ayudarte?
                </div>
            </div>
            <div class="input-group">
                <input type="text" id="userInput" placeholder="Escribe tu mensaje aquí..." />
                <button onclick="sendMessage()">Enviar</button>
            </div>
        </div>

        <div class="version">
            <strong>Versión:</strong> 1.0.5 | <strong>Estado:</strong> ✅ Desplegado automáticamente
        </div>
    </div>

    <script>
        function sendMessage() {
            const input = document.getElementById('userInput');
            const message = input.value.trim();
            
            if (message === '') return;
            
            const chatBox = document.getElementById('chatBox');
            
            // Agregar mensaje del usuario
            const userMsg = document.createElement('div');
            userMsg.className = 'message user-message';
            userMsg.textContent = message;
            chatBox.appendChild(userMsg);
            
            input.value = '';
            
            // Llamar a la API
            fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            })
            .then(response => response.json())
            .then(data => {
                const botMsg = document.createElement('div');
                botMsg.className = 'message bot-message';
                botMsg.textContent = data.response;
                chatBox.appendChild(botMsg);
                
                chatBox.scrollTop = chatBox.scrollHeight;
            });
            
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
        document.getElementById('userInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "version": "1.0.5"}), 200

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    
    bot_response = ai_bot.get_response(user_message)
    
    return jsonify({"response": bot_response}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
