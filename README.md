# 📚 DocuMind AI – Intelligent Document Assistant

DocuMind AI is a Python-based document assistant built using Streamlit. It helps users extract text from PDF documents, generate quick summaries, and find relevant information by asking questions.

## 🚀 Features

- **PDF Text Extraction:** Extract text from uploaded PDF documents.
- **Document Analysis:** View extracted text page by page.
- **Quick Summary:** Generate concise summaries from PDF content.
- **Ask Documents:** Find relevant sentences based on user questions.
- **Source Reference:** View the page number where matching information was found.
- **Download Summary:** Download the generated summary as a text file.

## 🛠️ Technologies Used

- Python
- Streamlit
- PyPDF2
- Regular Expressions
- Collections (Counter)

## 📂 Project Structure

```text
DocuMindAI/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/vishnu-ot7/DocuMind-AI.git
```

**2. Open the project folder**

```bash
cd DocuMind-AI
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment (Windows)**

```powershell
.venv\Scripts\activate
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## 💡 How It Works

1. Upload a PDF document.
2. Extract text from the document.
3. Generate a quick summary.
4. Enter questions to find relevant information.
5. View matching content along with its source page number.

## ⚠️ Limitations

- Scanned PDFs without selectable text are not supported because OCR is not currently implemented.
- Summarization uses word-frequency-based extractive techniques.
- Question answering uses keyword matching rather than a generative AI model.

## 👩‍💻 Developer

**Vishnupriya S**

GitHub: [vishnu-ot7](https://github.com/vishnu-ot7)

---

⭐ If you find this project interesting, feel free to explore the repository!