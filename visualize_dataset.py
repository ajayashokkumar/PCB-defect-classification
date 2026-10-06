import tensorflow as tf
import matplotlib.pyplot as plt

train_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\dataset\train"

dataset = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    image_size=(224, 224),
    batch_size=16,
    shuffle=True,
    seed=42
)

class_names = dataset.class_names

plt.figure(figsize=(12, 8))

for images, labels in dataset.take(1):
    for i in range(12):
        plt.subplot(3, 4, i + 1)
        plt.imshow(images[i].numpy().astype("uint8"))
        plt.title(class_names[labels[i]])
        plt.axis("off")

plt.tight_layout()
plt.show()