
import torch
import torch.nn as nn


class Autoencoder(nn.Module):

    def __init__(self, input_size=10):
        super(Autoencoder, self).__init__()

        # Encoder: Compresses input data
        self.encoder = nn.Sequential(
            nn.Linear(input_size, 6),
            nn.ReLU(),
            nn.Linear(6, 3),
            nn.ReLU()
        )

        # Decoder: Reconstructs input data
        self.decoder = nn.Sequential(
            nn.Linear(3, 6),
            nn.ReLU(),
            nn.Linear(6, input_size)
        )

    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)

        return decoded


if __name__ == "__main__":

    model = Autoencoder(input_size=10)

    sample = torch.rand(1, 10)

    output = model(sample)

    print("AETHERHOUND AUTOENCODER")
    print("----------------------")
    print("Input shape:", sample.shape)
    print("Output shape:", output.shape)
    print("Autoencoder model working successfully!")
