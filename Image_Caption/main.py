from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image

# Load pretrained BLIP model
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

# Load image
image_path = input("Enter image path: ")
image = Image.open(image_path).convert("RGB")

# Process image
inputs = processor(images=image, return_tensors="pt")

# Generate caption
output = model.generate(
    **inputs,
    max_new_tokens=30,
    num_beams=5,
    early_stopping=True
)

# Decode caption
caption = processor.decode(output[0], skip_special_tokens=True)

print("\nGenerated Caption:")
print(caption)