# design and implement a CNN model (with 2 layers of convolutionns) to classify multi category image datasets. Record the accuracy corresponding to the number of epochs. Use the appropriate datasets


# Import libraries
import tensorflow as tf
from tensorflow.keras import layers, models
import matplotlib.pyplot as plt

# 1. Load CIFAR-10 dataset (10 classes)
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.cifar10.load_data()

# 2. Preprocess data
x_train, x_test = x_train / 255.0, x_test / 255.0   # Normalize images (0–1)
y_train = tf.keras.utils.to_categorical(y_train, 10)  # One-hot encode labels
y_test = tf.keras.utils.to_categorical(y_test, 10)

# 3. Build CNN model (2 convolution layers)
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(32,32,3)), # Conv1
    layers.MaxPooling2D(2,2),

    layers.Conv2D(64, (3,3), activation='relu'),  # Conv2
    layers.MaxPooling2D(2,2),

    layers.Flatten(),                  # Convert 2D → 1D
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')  # Output (10 classes)
])

# 4. Compile model
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# 5. Train model
epochs = 10
history = model.fit(x_train, y_train,
                    epochs=epochs,
                    validation_data=(x_test, y_test))

# 6. Plot accuracy vs epochs
plt.plot(history.history['accuracy'], label='Train')
plt.plot(history.history['val_accuracy'], label='Validation')
plt.xlabel('Epochs')
plt.ylabel('Accuracy')
plt.legend()
plt.title('Accuracy vs Epochs')
plt.show()