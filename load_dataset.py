import tensorflow as tf

train_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\dataset\train"
val_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\dataset\validation"
test_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\dataset\test"

IMG_SIZE = (224, 224)
BATCH_SIZE = 16

train_dataset = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True,
    seed=42
)

validation_dataset = tf.keras.utils.image_dataset_from_directory(
    val_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

test_dataset = tf.keras.utils.image_dataset_from_directory(
    test_dir,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

print("Classes:", train_dataset.class_names)