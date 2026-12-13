
import torch
import torch.nn as nn
import torch.optim as optim

from signal_simulator import (
    generate_rf_signal,
    generate_acoustic_signal
)

from autoencoder import Autoencoder


# Generate normal training signals
rf_data = generate_rf_signal(
    samples=1000,
    include_anomalies=False
)

acoustic_data = generate_acoustic_signal(
    samples=1000,
    include_anomalies=False
)


# Combine RF and acoustic data
combined_data = rf_data + acoustic_data

# Convert data into PyTorch tensor
data = torch.tensor(
    combined_data,
    dtype=torch.float32
).reshape(-1, 10)


# Create Autoencoder
model = Autoencoder(input_size=10)

# Loss function and optimizer
criterion = nn.MSELoss()

optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)


# Train the model
epochs = 100

print("AETHERHOUND MODEL TRAINING")
print("--------------------------")

for epoch in range(epochs):

    output = model(data)

    loss = criterion(output, data)

    optimizer.zero_grad()

    loss.backward()

    optimizer.step()

    if (epoch + 1) % 10 == 0:
        print(
            f"Epoch [{epoch + 1}/{epochs}], "
            f"Loss: {loss.item():.6f}"
        )


# Save trained model
torch.save(
    model.state_dict(),
    "models/aetherhound_autoencoder.pth"
)

print("--------------------------")
print("Model training completed!")
print("Model saved successfully!")
