# Cat vs Dog Classifier

This project implements a **convolutional neural network (CNN)** to classify images as either "cat" or "dog" using **TensorFlow/Keras**. It includes a **Gradio** interface for user-friendly image classification.

---

## Project Overview

The Cat vs Dog Classifier uses a CNN to distinguish between images of cats and dogs. The model is trained on a dataset of labeled images and deployed via a Gradio web interface, allowing users to upload images and receive classification results with confidence scores.

---

##Requirements

-   **Python 3.9 or 3.10**
-   Virtual environment (recommended)
-   Required Python packages (listed in `requirements.txt`):
    -   `tensorflow==2.17.0`
    -   `keras==3.6.0`
    -   `gradio==5.4.0`
    -   `numpy==2.1.2`
    -   `matplotlib==3.9.2`
    -   `opencv-python==4.10.0.84`
    -   `scipy==1.12.0`

---

##Setup Instructions

1.  **Clone the Repository** (if hosted on a version control platform):

    ```bash
    git clone <repository-url>
    cd cat_vs_dog
    ```

2.  **Create and Activate a Virtual Environment**:

    ```bash
    python3.9 -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install Dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Prepare the Dataset**:
    -   Follow the instructions in **Downloading the Dataset** to obtain the Cats vs Dogs dataset.
    -   Organize the images into the following structure:

    ```
    cat_vs_dog/
    └── dataset/
        ├── cats/
        │   ├── cat1.jpg
        │   ├── cat2.jpg
        │   └── ...
        └── dogs/
            ├── dog1.jpg
            ├── dog2.jpg
            └── ...
    ```

5.  **Verify Python Version**:

    ```bash
    python --version
    ```
    Ensure it shows **Python 3.9.x** or **3.10.x**.

---

## Downloading the Dataset

Download :https://download.microsoft.com/download/3/e/1/3e1c3f21-ecdb-4869-8368-6deba77b919f/kagglecatsanddogs_5340.zip

                or

                
The project uses the Kaggle Cats vs Dogs dataset. Follow these steps to download it:

1.  **Create a Kaggle Account**:
    -   Go to Kaggle and sign up or log in.

2.  **Obtain a Kaggle API Key**:
    -   Go to your Kaggle account settings (click your profile picture > Account > API).
    -   Click "Create New API Token" to download `kaggle.json`.

3.  **Place `kaggle.json` in `~/.kaggle/`** (create the folder if it doesn’t exist):
    ```bash
    mkdir -p ~/.kaggle
    mv ~/Downloads/kaggle.json ~/.kaggle/
    chmod 600 ~/.kaggle/kaggle.json
    ```

4.  **Install the Kaggle CLI**:

    ```bash
    pip install kaggle
    ```

5.  **Download the Dataset**:
    -   Run the following command to download the Cats vs Dogs dataset:
    ```bash
    kaggle competitions download -c dogs-vs-cats
    ```

6.  **Extract and Organize the Dataset**:
    -   Unzip the downloaded file:
    ```bash
    unzip dogs-vs-cats.zip -d dataset
    cd dataset
    unzip train.zip
    ```
    -   Organize the images into `cats` and `dogs` folders:
    ```bash
    mkdir -p cats dogs
    mv train/cat*.jpg cats/
    mv train/dog*.jpg dogs/
    ```
    -   The final structure should be:
    ```
    cat_vs_dog/
    └── dataset/
        ├── cats/
        │   ├── cat.0.jpg
        │   ├── cat.1.jpg
        │   └── ...
        └── dogs/
            ├── dog.0.jpg
            ├── dog.1.jpg
            └── ...
    ```

---

##  Dataset

The project uses the Kaggle Cats vs Dogs dataset, which contains 25,000 labeled images of cats and dogs (12,500 per class). The images should be placed in the `dataset/cats` and `dataset/dogs` folders as described above.

---

## Usage

### Train the Model

Run the training script to build and train the CNN model:

```bash
python train.py




 File Structure
cat_vs_dog/
├── dataset/              # Dataset directory
│   ├── cats/             # Contains cat images
│   └── dogs/             # Contains dog images
├── .venv/                # Virtual environment
├── model.py              # CNN model definition
├── train.py              # Script to train the model
├── app.py                # Gradio interface for predictions
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation



 ##Troubleshooting

ModuleNotFoundError: Ensure all dependencies are installed in the virtual environment (pip install -r requirements.txt).

Dataset Issues: Verify that dataset/cats and dataset/dogs contain images. Check the Downloading the Dataset section for correct setup.

Gradio Port Conflict: If port 7860 is in use, specify a different port:

python app.py --port 8000

Python Version: Use Python 3.9 or 3.10. If issues persist, recreate the virtual environment:

rm -rf .venv
python3.9 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

urllib3 Warning: To suppress the LibreSSL warning, install a compatible version:

pip install urllib3==1.26.20
Kaggle API Issues: Ensure kaggle.json is correctly placed in ~/.kaggle/ and has the right permissions (chmod 600 ~/.kaggle/kaggle.json).
