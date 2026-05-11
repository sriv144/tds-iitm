from PIL import Image

# Step 1: Open the original image
img = Image.open('img-tds.png')

# Step 2: Convert to an indexed color palette
# The 'P' stands for Palette. Since the image has very few flat colors,
# mapping it to a 256-color palette changes nothing visually, but shrinks the file.
compressed_img = img.convert('P', palette=Image.ADAPTIVE)

# Step 3: Save it with maximum optimization
# 'optimize=True' strips out unnecessary metadata and squishes the data further.
compressed_img.save('compressed_image.png', optimize=True)

print("Compression complete!")