from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jardín de Flores - Irina</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 50%, #ff9a9e 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 30px;
            padding: 50px;
            max-width: 900px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
        }
        
        h1 {
            text-align: center;
            background: linear-gradient(135deg, #ff6b9d, #c44569);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3em;
            margin-bottom: 10px;
        }
        
        .subtitle {
            text-align: center;
            color: #888;
            font-size: 1.2em;
            margin-bottom: 40px;
        }
        
        .info-section {
            background: linear-gradient(135deg, rgba(255, 107, 157, 0.1), rgba(196, 69, 105, 0.1));
            padding: 30px;
            border-radius: 20px;
            margin-bottom: 30px;
            border-left: 5px solid #ff6b9d;
        }
        
        .info-section h2 {
            color: #c44569;
            margin-bottom: 15px;
        }
        
        .info-section p {
            color: #555;
            line-height: 1.8;
            font-size: 1.1em;
        }
        
        .flower-facts {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }
        
        .fact-card {
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(255, 107, 157, 0.2);
            transition: transform 0.3s ease;
            border: 2px solid transparent;
        }
        
        .fact-card:hover {
            transform: translateY(-10px);
            border-color: #ff6b9d;
        }
        
        .fact-card h3 {
            color: #c44569;
            margin-bottom: 10px;
        }
        
        .fact-card p {
            color: #666;
            font-size: 0.95em;
        }
        
        .footer {
            text-align: center;
            margin-top: 40px;
            color: #888;
            font-style: italic;
        }
        
        .flower {
            display: inline-block;
            animation: sway 2s ease-in-out infinite;
        }
        
        @keyframes sway {
            0%, 100% { transform: rotate(-5deg); }
            50% { transform: rotate(5deg); }
        }
        
        .heart {
            color: #ff6b9d;
            animation: pulse 1.5s ease-in-out infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.2); }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1><span class="flower">🌸</span> Jardín de Flores <span class="flower">🌺</span></h1>
        <p class="subtitle">La belleza de la naturaleza en cada pétalo <span class="heart">💕</span></p>
        
        <div class="info-section">
            <h2>🌷 El Lenguaje de las Flores</h2>
            <p>
                Las flores han sido mensajeras de emociones desde tiempos antiguos. 
                Cada flor tiene un significado especial y único, capaz de expresar 
                sentimientos que a veces las palabras no pueden transmitir. 
                Descubre el maravilloso mundo floral y sus secretos.
            </p>
        </div>
        
        <div class="flower-facts">
            <div class="fact-card">
                <h3>🌹 Rosa Roja</h3>
                <p>Símbolo universal del amor verdadero y la pasión profunda entre dos almas.</p>
            </div>
            
            <div class="fact-card">
                <h3>🌻 Girasol</h3>
                <p>Representa la alegría, la vitalidad y la admiración. Siempre busca la luz.</p>
            </div>
            
            <div class="fact-card">
                <h3>🌸 Flor de Cerezo</h3>
                <p>Simboliza la belleza efímera de la vida y los nuevos comienzos.</p>
            </div>
            
            <div class="fact-card">
                <h3>🪻 Lavanda</h3>
                <p>Transmite calma, serenidad y pureza. Perfecta para la relajación.</p>
            </div>
            
            <div class="fact-card">
                <h3>🌺 Hibisco</h3>
                <p>Representa la belleza delicada y la feminidad en muchas culturas.</p>
            </div>
            
            <div class="fact-card">
                <h3>🌼 Margarita</h3>
                <p>Símbolo de inocencia, pureza y amor verdadero. Simple pero hermosa.</p>
            </div>
        </div>
        
        <div class="footer">
            <p>🌸 Proyecto CI/CD - Examen Final 🌸</p>
            <p>Desarrollado con amor por Irina</p>
            <p>Desplegado automáticamente con GitHub Actions + Docker + Traefik</p>
        </div>
    </div>
</body>
</html>
    '''

@app.route('/health')
def health():
    return {'status': 'ok', 'message': 'Jardin de Flores funcionando correctamente'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=False)
