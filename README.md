# AI English Compliance Checker

A FastAPI-based web application that analyzes English documents for grammar, style, and compliance issues, and can automatically rewrite text for clarity and download the rewritten files. Powered by spaCy, LanguageTool, and configurable rule sets.

---

## Features

- **Document Upload:** Supports `.txt`, `.docx`, and `.pdf` files.
- **Grammar & Compliance Analysis:** Uses spaCy and LanguageTool for deep grammar and style checks.
- **Custom Rule Engine:** Easily extend compliance checks via YAML rule files.
- **Automated Rewriting:** Rewrites text for clarity and compliance using configurable rules.
- **Compliance Reports:** Generates plain-text reports summarizing issues and suggestions.
- **Downloadable Results:** Download rewritten documents and compliance reports.
- **REST API:** FastAPI endpoints for integration and automation.
- **Logging & Configurability:** YAML-based configuration for easy customization.

---

## Project Structure

```
AIEnglishComplianceChecker/
├── config/
│   ├── app_config.yaml
│   ├── grammar_rules.yaml
│   └── ... (other configs)
├── data/
│   ├── upload/
│   ├── output/
│   ├── processed/
│   └── reports/
├── logs/
├── src/
│   ├── api/
│   ├── config/
│   ├── grammar/
│   ├── logger/
│   ├── schemas/
│   ├── services/
│   └── utils/
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. **Clone the Repository**
```sh
git clone https://github.com/yourusername/AIEnglishComplianceChecker.git
cd AIEnglishComplianceChecker
```

### 2. **Install Python Dependencies**
```sh
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. **Install Java (Required for LanguageTool)**
- **macOS (with Homebrew):**
  ```sh
  brew install openjdk@21
  echo 'export PATH="/usr/local/opt/openjdk@21/bin:$PATH"' >> ~/.zshrc
  source ~/.zshrc
  ```
- **Verify:**
  ```sh
  java -version
  ```

### 4. **Download and Run LanguageTool Server**
- [Download the stable LanguageTool standalone server](https://languagetool.org/download/).
- Unzip and run:
  ```sh
  java -jar languagetool-server.jar
  ```
- By default, it runs at `http://localhost:8081`.

### 5. **Configure the App**
- Edit `config/app_config.yaml` and `config/grammar_rules.yaml` as needed.

### 6. **Run the Application**
```sh
uvicorn main:app --reload
```
- Access the API at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## Usage

- **Upload a document:**  
  `POST /upload`
- **Analyze a document:**  
  `POST /analyze`
- **Rewrite a document:**  
  `POST /rewrite`
- **Download results:**  
  `GET /download`


---

## Testing

Run all tests with:
```sh
pytest
```

---

## Configuration

- **Grammar/Compliance Rules:**  
  Edit `config/grammar_rules.yaml` to add or modify compliance checks.
- **App Settings:**  
  Edit `config/app_config.yaml` for paths, features, and more.

---

## Troubleshooting

- **LanguageTool Rate Limit:**  
  Always run your own local LanguageTool server for unlimited checks.
- **Java Not Found:**  
  Ensure Java is installed and in your `PATH`. Restart your terminal or IDE after changes.
- **SpaCy Model Not Found:**  
  Install with:
  ```sh
  python -m spacy download en_core_web_sm
  ```

---


---

## Acknowledgments

- [spaCy](https://spacy.io/)
- [LanguageTool](https://languagetool.org/)
- [FastAPI](https://fastapi.tiangolo.com/)

---

*For questions or contributions, please open an issue or pull request!*

