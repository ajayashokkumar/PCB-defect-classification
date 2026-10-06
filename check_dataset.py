import os

dataset_path = r"C:\Users\USER\OneDrive\Desktop\pcb\archive (6)\PCB_DATASET\images"

classes = os.listdir(dataset_path)

print("Classes:")
for class_name in classes:
    class_path = os.path.join(dataset_path, class_name)
    if os.path.isdir(class_path):
        images = os.listdir(class_path)
        print(class_name, ":", len(images), "images")