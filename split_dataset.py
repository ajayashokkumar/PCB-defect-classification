import os
import shutil
import random

source_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\archive (6)\PCB_DATASET\images"
output_dir = r"C:\Users\USER\OneDrive\Desktop\pcb\dataset"

train_ratio = 0.70
val_ratio = 0.15

random.seed(42)

# Only use these six defect folders
classes = [
    "Missing_hole",
    "Mouse_bite",
    "Open_circuit",
    "Short",
    "Spur",
    "Spurious_copper"
]

for class_name in classes:

    class_path = os.path.join(source_dir, class_name)

    images = [
        file for file in os.listdir(class_path)
        if file.lower().endswith((".jpg", ".jpeg", ".png"))
    ]

    random.shuffle(images)

    total = len(images)

    train_end = int(total * train_ratio)
    val_end = train_end + int(total * val_ratio)

    train_images = images[:train_end]
    val_images = images[train_end:val_end]
    test_images = images[val_end:]

    splits = {
        "train": train_images,
        "validation": val_images,
        "test": test_images
    }

    for split, split_images in splits.items():

        destination_dir = os.path.join(
            output_dir, split, class_name
        )

        os.makedirs(destination_dir, exist_ok=True)

        for image in split_images:

            source_file = os.path.join(class_path, image)
            destination_file = os.path.join(destination_dir, image)

            shutil.copy2(source_file, destination_file)

    print(
        class_name,
        "-> Train:", len(train_images),
        "Validation:", len(val_images),
        "Test:", len(test_images)
    )

print("\nDataset splitting completed!")