from PIL import Image
import matplotlib.pyplot as plt

image_path = r"C:\Users\USER\OneDrive\Desktop\pcb\archive (6)\PCB_DATASET\images\Missing_hole\01_missing_hole_01.jpg"

image = Image.open(image_path)

print("Image size:", image.size)
print("Image mode:", image.mode)

plt.imshow(image)
plt.title("PCB - Missing Hole")
plt.axis("off")
plt.show()