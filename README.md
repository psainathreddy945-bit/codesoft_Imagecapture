# 🖼️ AI Image Caption Generator

An AI-powered image captioning application built with **Python**, **Hugging Face Transformers**, and the **BLIP (Bootstrapping Language-Image Pre-training)** model. The application automatically generates a natural language description for any input image.

---

## 🚀 Features

- Generate captions for images using AI
- Uses the pretrained BLIP Image Captioning model
- Supports JPG, JPEG, and PNG images
- Simple command-line interface
- Easy to customize and extend

---

## 🛠️ Technologies Used

- Python 3
- Hugging Face Transformers
- PyTorch
- Pillow (PIL)

---

## 📂 Project Structure

```
Image-Caption-Generator/
│
├── main.py
├── requirements.txt
├── sample.jpg
└── README.md
```

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/image-caption-generator.git
```

### 2. Navigate to the project directory

```bash
cd image-caption-generator
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

Or install them manually:

```bash
pip install transformers torch pillow
```

---

## ▶️ How to Run

Run the program:

```bash
python main.py
```

Enter the image path when prompted:

```
Enter image path: dog.jpg
```

Example output:

```
Generated Caption:
a brown dog running through a grassy field
```

---

## 📸 Supported Image Formats

- JPG
- JPEG
- PNG

---

## 🧠 How It Works

1. Loads the pretrained **BLIP Image Captioning** model.
2. Accepts an image path from the user.
3. Opens and processes the image using the BLIP processor.
4. Generates a descriptive caption using the transformer model.
5. Displays the generated caption.

---

## 🤖 Model Used

**BLIP (Bootstrapping Language-Image Pre-training)**

BLIP is a vision-language model developed by Salesforce for tasks such as:

- Image Captioning
- Visual Question Answering (VQA)
- Image-Text Retrieval

In this project, the **`Salesforce/blip-image-captioning-base`** pretrained model is used to generate captions for images.

---

## 📷 Example

### Input

```
Image: dog.jpg
```

### Output

```
Generated Caption:
a brown dog running through a grassy field
```

---

## 📈 Future Improvements

- Batch image captioning
- Web interface using Flask or Streamlit
- Upload images through a GUI
- Support multiple languages
- Save captions to a text or CSV file
- Fine-tune the model on custom datasets

---

## 🎯 Learning Outcomes

This project helps you understand:

- Image Captioning
- Vision-Language Models
- Hugging Face Transformers
- BLIP Architecture
- Image preprocessing with Pillow
- AI model inference using PyTorch

---

## 📄 Requirements

Example `requirements.txt`:

```
transformers
torch
pillow
```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.
