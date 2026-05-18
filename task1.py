import numpy as np
import matplotlib.pyplot as plt
#1. Download & Load Dataset 
from tensorflow.keras.datasets import mnist
print("Loading MNIST dataset...")
(X_train, y_train), (X_test, y_test) = mnist.load_data()
print(f"Training samples : {X_train.shape[0]}")
print(f"Test     samples : {X_test.shape[0]}")
print(f"Image dimensions : {X_train.shape[1]}×{X_train.shape[2]} pixels")

# 2. Pre-process 
# Normalise pixel values from [0, 255] → [0.0, 1.0]
X_train = X_train.astype("float32") / 255.0
X_test  = X_test.astype("float32")  / 255.0
# Flatten 28×28 images into 784-element vectors
X_train_flat = X_train.reshape(X_train.shape[0], -1)   # (60000, 784)
X_test_flat  = X_test.reshape(X_test.shape[0], -1)     # (10000, 784)

# ── 3. Visualise Sample Images 
fig, axes = plt.subplots(2, 5, figsize=(12, 5))
fig.suptitle("MNIST Sample Images – Digits 0–9", fontsize=14, fontweight="bold")
for digit in range(10):
    idx = np.where(y_train == digit)[0][0]
    row, col = divmod(digit, 5)
    axes[row, col].imshow(X_train[idx], cmap="gray")
    axes[row, col].set_title(f"Label: {digit}")
    axes[row, col].axis("off")
plt.tight_layout()
plt.savefig("mnist_samples.png", dpi=150)
plt.show()
print("Sample image saved → mnist_samples.png")

# ── 4. Build the Model
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.utils import to_categorical

# One-hot encode labels  e.g. 3 → [0,0,0,1,0,0,0,0,0,0]
y_train_ohe = to_categorical(y_train, num_classes=10)
y_test_ohe  = to_categorical(y_test,  num_classes=10)

model = Sequential([
    # Hidden layer 1 – 128 neurons, ReLU activation
    Dense(128, activation="relu", input_shape=(784,), name="hidden_layer_1"),
    Dropout(0.2, name="dropout_1"),           # regularisation: drop 20 % of neurons

    # Hidden layer 2 – 64 neurons, ReLU activation
    Dense(64, activation="relu", name="hidden_layer_2"),
    Dropout(0.2, name="dropout_2"),

    # Output layer – 10 neurons (one per digit), Softmax → probabilities
    Dense(10, activation="softmax", name="output_layer"),
])

model.summary()

# ── 5. Compile 
model.compile(
    optimizer="adam",                         # adaptive learning-rate optimiser
    loss="categorical_crossentropy",          # multi-class classification loss
    metrics=["accuracy"],
)

# ── 6. Train
print("\nTraining model …")
history = model.fit(
    X_train_flat, y_train_ohe,
    epochs=10,
    batch_size=128,
    validation_split=0.1,                     # 10 % of training data for validation
    verbose=1,
)

# ── 7. Evaluate
test_loss, test_acc = model.evaluate(X_test_flat, y_test_ohe, verbose=0)
print(f"\nTest Accuracy : {test_acc * 100:.2f} %")
print(f"Test Loss     : {test_loss:.4f}")

# ── 8. Plot Training History
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
fig.suptitle("Training History", fontsize=14, fontweight="bold")
ax1.plot(history.history["accuracy"],     label="Train Accuracy")
ax1.plot(history.history["val_accuracy"], label="Val  Accuracy")
ax1.set_xlabel("Epoch")
ax1.set_ylabel("Accuracy")
ax1.set_title("Accuracy over Epochs")
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.plot(history.history["loss"],     label="Train Loss")
ax2.plot(history.history["val_loss"], label="Val  Loss")
ax2.set_xlabel("Epoch")
ax2.set_ylabel("Loss")
ax2.set_title("Loss over Epochs")
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("training_history.png", dpi=150)
plt.show()
print("Training history plot saved → training_history.png")

# ── 9. Predict on Sample Test Images
predictions = model.predict(X_test_flat[:10])
predicted_labels = np.argmax(predictions, axis=1)

fig, axes = plt.subplots(2, 5, figsize=(12, 5))
fig.suptitle("Model Predictions on 10 Test Images", fontsize=14, fontweight="bold")

for i, ax in enumerate(axes.flat):
    ax.imshow(X_test[i], cmap="gray")
    color = "green" if predicted_labels[i] == y_test[i] else "red"
    ax.set_title(f"Pred: {predicted_labels[i]}  True: {y_test[i]}", color=color)
    ax.axis("off")

plt.tight_layout()
plt.savefig("predictions.png", dpi=150)
plt.show()
print("Prediction results saved → predictions.png")

# 10. Save Model 
model.save("mnist_model.h5")
print("\nModel saved → mnist_model.h5")
print("\nDone! ✓")