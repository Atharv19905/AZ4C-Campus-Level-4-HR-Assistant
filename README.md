# AZ4C Campus Challenge – Level 4
## HR Policy Assistant

An evidence-based HR Policy Assistant that answers employee questions using an employee handbook. It combines section-aware document chunking, keyword retrieval, semantic retrieval, hybrid search, and LLM-based answer generation to provide relevant answers with policy section references.

If the handbook does not provide sufficient supporting information, the assistant responds with **"Please ask HR for confirmation."** rather than making unsupported assumptions.

---

## Features

- **Section-aware chunking:** Splits the employee handbook into meaningful chunks while preserving section numbers, titles, and content.
- **Superseded policy filtering:** Identifies outdated policies and excludes them from retrieval.
- **Keyword retrieval:** Finds relevant handbook sections using keyword matching and TF-IDF-style scoring.
- **Semantic retrieval:** Uses sentence embeddings to identify relevant content based on meaning.
- **Hybrid retrieval:** Combines keyword and semantic retrieval to improve relevant section ranking.
- **LLM-based answer generation:** Generates structured answers using retrieved handbook evidence.
- **Evidence validation:** Checks whether the supporting quotation exists in the selected policy section.
- **Conservative refusal:** Returns an HR referral when the available evidence does not sufficiently support an answer.
- **Dynamic table handling:** Extracts hotel limits from the handbook table and calculates the applicable city increase.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Semantic embeddings | Sentence Transformers |
| Embedding model | all-MiniLM-L6-v2 |
| Similarity calculation | Scikit-learn |
| Language model | Llama 3.2 |
| Local LLM runtime | Ollama |
| Retrieval | Custom keyword, semantic and hybrid retrieval |
| LLM communication | OpenAI-compatible API |

## Project Architecture

```text
Employee Handbook
       |
       v
   load_handbook()
       |
       v
 Section-aware Chunking
       |
       v
 Superseded Policy Filtering
       |
       v
  Hybrid Retrieval
   /           \
  v             v
Keyword       Semantic
Search        Search
   \           /
    \         /
       v
 Relevant Policy Sections
       |
       v
  LLM Answer Generation
       |
       v
 Evidence Validation
       |
       v
 Final Answer + Section
       |
       v
 Unsupported? -> Please ask HR
```

## Project Structure

```text
AZ4C-CAMPUS-L4-hr-assistant-starter/
│
├── assistant/
│   ├── __init__.py
│   ├── qa.py
│   ├── chunking.py
│   ├── retrieval.py
│   ├── semantic.py
│   ├── hybrid.py
│   └── llm.py
│
├── data/
│   ├── handbook.md
│   └── sample_qa.json
│
├── test_chunking.py
├── test_hybrid.py
├── test_answer.py
├── requirements.txt
├── README.md
└── research.md
```

*The structure above describes the main project files; additional test or supporting files may also be present.*

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/Atharv19905/AZ4C-Campus-Level-4-HR-Assistant.git
cd AZ4C-Campus-Level-4-HR-Assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Install Ollama from:

https://ollama.com/

Download the Llama 3.2 model:

```powershell
ollama pull llama3.2
```

Ensure Ollama is running locally. Its default API endpoint is:

```text
http://localhost:11434/v1
```

### 5. Configure environment variables (optional)

The default LLM configuration uses Ollama and Llama 3.2.

You can override the configuration in PowerShell:

```powershell
$env:LLM_BASE_URL="http://localhost:11434/v1"
$env:LLM_MODEL="llama3.2"
```

For providers requiring authentication, configure `LLM_API_KEY` using an environment variable. Never commit API keys or `.env` secrets to GitHub.

The handbook path defaults to `data/handbook.md`. It can be overridden using `HANDBOOK_PATH`.

## Testing with a Custom or Unseen Handbook

The assistant supports testing with a different employee handbook without modifying the source code.

The handbook path can be configured using the `HANDBOOK_PATH` environment variable.

### Windows PowerShell

```powershell
$env:HANDBOOK_PATH="C:\path\to\your\custom_handbook.md"
python test_answer.py
```

### Using the default handbook

If `HANDBOOK_PATH` is not configured, the assistant automatically loads:

```text
data/handbook.md
```

### Important

The custom handbook should follow a compatible Markdown structure with numbered policy sections so that section-aware chunking and retrieval can identify the relevant policies.

Policy values are read dynamically from the supplied handbook rather than hardcoded into the answers.

## Running the Tests

Run the following commands from the project root:

### Test 1: Document chunking

```powershell
python test_chunking.py
```

Checks section-aware chunk creation and superseded policy identification.

### Test 2: Hybrid retrieval

```powershell
python test_hybrid.py
```

Checks whether different question phrasings retrieve the relevant handbook sections.

### Test 3: Answer generation

```powershell
python test_answer.py
```

Tests LLM-based answer generation, section references, evidence validation, numerical policy questions, and unsupported questions.

## Example Questions

| Employee question | Expected result |
|---|---|
| How many days of earned leave do I get? | Retrieves section 4.2 |
| What is the notice period? | Retrieves section 8.1 |
| How many days can I work from home? | Retrieves section 5.1 |
| What is the highest hotel limit per night? | Retrieves section 6.2 and calculates the applicable limit |
| Do employees get free international holidays? | Please ask HR for confirmation |

## Design Considerations

### 1. Avoiding outdated policies

Superseded handbook content is identified during chunking and excluded from retrieval to reduce the possibility of answering using outdated rules.

### 2. Combining keyword and semantic retrieval

Keyword retrieval helps identify exact policy terms, while semantic retrieval helps with paraphrased questions. Hybrid retrieval combines their rankings to improve relevant section selection.

### 3. Evidence-based answers

The language model receives retrieved policy content as context and returns an answer, section identifier, and supporting quotation.

The supporting quotation is checked against the selected section. The system also checks whether the question's topic is covered by the evidence.

### 4. Handling unsupported questions

When the available policy evidence does not adequately support an answer, the system uses a conservative HR referral instead of guessing.

## Limitations

- Answer quality depends on the quality and completeness of the employee handbook.
- Retrieval and evidence checks reduce unsupported answers but cannot guarantee that every generated statement is logically entailed by the source.
- Semantic model loading and LLM generation require additional processing time.
- The current implementation is designed around the structure and policy content of the supplied handbook.

## AI Tool Usage Disclosure

AI tools were used during development as permitted by the challenge instructions.

- **ChatGPT:** Assisted with understanding requirements, discussing implementation approaches, debugging, testing guidance, and documentation preparation.
- **Ollama with Llama 3.2:** Used as the local language model for generating answers from retrieved handbook content.

The project implementation, integration, testing, and final verification were carried out as part of the development process. AI-generated suggestions and code were reviewed and tested before inclusion.

---

## Author

**Atharv Chougule**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/Atharv19905

LinkedIn: https://linkedin.com/in/atharv-chougule-185405313

---

**AZ4C Campus Challenge – Level 4 Submission**
