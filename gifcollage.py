import cv2
import os
from PIL import Image

# --- Config ---
imagefolder = r"/Users/alpdemir/Documents/opencv/imagecollage2/images"
videoname = "My_First_Video.avi"
valid_extensions = ('.gif')  # Allowed formats

# --- Step 1: Change to images folder ---
os.chdir(imagefolder)

# --- Step 2: Calculate average width and height ---
averageheight = 0
averagewidth = 0
numberofimages = len([file for file in os.listdir(imagefolder) if file.lower().endswith(valid_extensions)])

for i in os.listdir(imagefolder):
    if i.lower().endswith(valid_extensions):  
        im = Image.open(os.path.join(imagefolder, i))
        width, height = im.size
        averageheight += height
        averagewidth += width

averagewidth = int(averagewidth / numberofimages)
averageheight = int(averageheight / numberofimages)

# --- Step 3: Resize all images to same size ---
for i in os.listdir(imagefolder):
    if i.lower().endswith(valid_extensions):   
        im = Image.open(os.path.join(imagefolder, i))
        imageresize = im.resize((averagewidth, averageheight), Image.LANCZOS)
        # Save all images as JPEG for consistency
        new_name = os.path.splitext(i)[0] + ".gif"
        imageresize.save(os.path.join(imagefolder, new_name), "GIF", quality=95)

# --- Step 4: Video Generator ---
def videogenerator():
    images = [i for i in os.listdir(".") if i.lower().endswith(('.gif', '.mpg'))]
    images.sort()  # Optional: sort alphabetically

    # Read first image to get video dimensions
    frame = cv2.imread(os.path.join(".", images[0]))
    height, width, layers = frame.shape

    video_format = cv2.VideoWriter_fourcc(*'MJPG')
    finalvideo = cv2.VideoWriter(videoname, video_format, 1, (width, height))

    for i in images:
        finalvideo.write(cv2.imread(os.path.join(".", i)))

    cv2.destroyAllWindows()
    finalvideo.release()
    print(f"✅ Video saved as {videoname}")

videogenerator()