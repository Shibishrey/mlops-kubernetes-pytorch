import torch
import torch.nn as nn
import torch.optim as optim
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple Linear Regression Model
class LinearRegressionModel(nn.Module):
    def __init__(self):
        super(LinearRegressionModel, self).__init__()
        self.linear = nn.Linear(1, 1)

    def forward(self, x):
        return self.linear(x)

# Global variables
model = LinearRegressionModel()
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

is_trained = False

@app.route('/train', methods=['GET', 'POST'])
def train():
    global is_trained
    
    # Dummy data for y = 2x
    x_train = torch.tensor([[1.0], [2.0], [3.0], [4.0]], dtype=torch.float32).to(device)
    y_train = torch.tensor([[2.0], [4.0], [6.0], [8.0]], dtype=torch.float32).to(device)

    criterion = nn.MSELoss()
    optimizer = optim.SGD(model.parameters(), lr=0.01)

    epochs = 100
    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad()
        outputs = model(x_train)
        loss = criterion(outputs, y_train)
        loss.backward()
        optimizer.step()

    is_trained = True
    return jsonify({
        "status": "Model trained successfully",
        "device_used": str(device),
        "loss": float(loss.item())
    })

@app.route('/predict', methods=['POST'])
def predict():
    if not is_trained:
        return jsonify({"error": "Model not trained yet. Call /train first."}), 400
        
    data = request.get_json()
    if 'input' not in data:
        return jsonify({"error": "Please provide 'input' in JSON body"}), 400
        
    input_val = float(data['input'])
    input_tensor = torch.tensor([[input_val]], dtype=torch.float32).to(device)
    
    model.eval()
    with torch.no_grad():
        prediction = model(input_tensor)
        
    return jsonify({
        "input": input_val,
        "prediction": float(prediction.item()),
        "device_used": str(device)
    })

@app.route('/', methods=['GET'])
def health_check():
    return jsonify({
        "status": "Healthy",
        "gpu_available": torch.cuda.is_available(),
        "device": str(device)
    })

if __name__ == '__main__':
    print(f"Starting server... GPU Available: {torch.cuda.is_available()}")
    app.run(host='0.0.0.0', port=5000)
