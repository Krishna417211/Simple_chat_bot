# Simple_chat_bot

# Simple AI Chatbot: From LSTM to LLM

This repository demonstrates the development of text generation systems, ranging from a custom-trained **Character-Level LSTM** (Long Short-Term Memory) model to modern **LLM integration** using the OpenAI API.

## 🚀 Features

* **Custom Shakespeare Generator:** A Deep Learning model trained on Shakespearean text using TensorFlow/Keras.
* **Predictive Text Logic:** Uses character-level sequence prediction to mimic specific literary styles.
* **Modern API Integration:** Implementation of a chatbot using OpenAI's `gpt-5-nano` model for high-quality, descriptive content generation.
* **Temperature Control:** Demonstrates how "creativity" in AI can be tuned using sampling temperatures.

## 📁 Project Structure

* `A_Simple_Chatbot.ipynb`: Implementation of the OpenAI API chatbot.
* `text_generator_train.py`: Training script for the LSTM model.
* `textgenerator.keras`: The saved weights of the trained LSTM model.
* `generate.py`: Script to load the model and generate custom text/poetry.

## 🛠️ Installation & Setup

### Prerequisites
* Python 3.8+
* TensorFlow 2.x
* OpenAI Python Library

### Steps
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
   cd your-repo-name
