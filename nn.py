class NeuralNetwork:
    def __init__(self, weights):
        self.weights = weights
        
        
    def forward_pass(self, data):
        prediction = 0
        
        for weight, value in zip(self.weights, data):
            prediction += weight * value
            
        return prediction
    

student_data = [0.5, 0.8, 0.7]
weights = [0.5, 0.3, 0.2]

nn = NeuralNetwork(weights)

predict = nn.forward_pass(student_data)

print(f"Prediction: {predict}")