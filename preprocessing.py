# import os
# import random
# import shutil

# # Paths
# images_dir = "images"       # your images folder
# labels_dir = "annotations"  # your annotations (.txt) folder

# output_dir = "dataset"  # where train/val split will be saved
# train_ratio = 0.8       # 80% train, 20% val

# # Create output folders
# for split in ["train", "val"]:
#     os.makedirs(os.path.join(output_dir, split, "images"), exist_ok=True)
#     os.makedirs(os.path.join(output_dir, split, "labels"), exist_ok=True)

# # Collect all images
# image_files = [f for f in os.listdir(images_dir) if f.endswith((".jpg", ".png", ".jpeg"))]
# random.shuffle(image_files)

# # Split dataset
# train_count = int(len(image_files) * train_ratio)
# train_files = image_files[:train_count]
# val_files = image_files[train_count:]

# def move_files(file_list, split):
#     for img_file in file_list:
#         # image path
#         src_img = os.path.join(images_dir, img_file)
#         dst_img = os.path.join(output_dir, split, "images", img_file)

#         # label path (same name, but .txt)
#         label_file = os.path.splitext(img_file)[0] + ".txt"
#         src_label = os.path.join(labels_dir, label_file)
#         dst_label = os.path.join(output_dir, split, "labels", label_file)

#         # copy image
#         shutil.copy(src_img, dst_img)

#         # copy label if exists
#         if os.path.exists(src_label):
#             shutil.copy(src_label, dst_label)

# # Move files
# move_files(train_files, "train")
# move_files(val_files, "val")

# print(f"✅ Done! {len(train_files)} images in train, {len(val_files)} images in val")



import cv2

input_path = r"C:\Users\DELL\Documents\PhoneUsageDetection\runs\detect\train613\test_video.avi"
output_path = r"C:\Users\DELL\Documents\PhoneUsageDetection\runs\detect\train613\test_video.mp4"

cap = cv2.VideoCapture(input_path)
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
fps = cap.get(cv2.CAP_PROP_FPS)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter(output_path, fourcc, fps, (w, h))

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    out.write(frame)

cap.release()
out.release()
print("✅ Converted video saved to:", output_path)
