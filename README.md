# API Autotest Generation with Ollama in Docker

This project demonstrates how to generate API autotests from an API specification using an Ollama model running inside a Docker container.

The generated tests use:

- Python 3
- Pytest
- Requests
- Ollama
- Docker

The public API used for testing is JSONPlaceholder:

https://jsonplaceholder.typicode.com

## Project Structure

```text
ollama-api-tests/
├── api_spec.md
├── generate_tests.py
├── prompt.txt
├── requirements.txt
├── run_ollama.ps1
├── README.md
└── tests/
    └── test_posts.py
```

## Requirements

Before running the project, install:

- Python 3
- Docker Desktop

## Start Ollama in Docker

Run the PowerShell script:

```powershell
.\run_ollama.ps1
```

The script starts Ollama in a Docker container and exposes port `11434`.

You can verify that the container is running with:

```powershell
docker ps
```

## Download the Model

The project uses:

```text
qwen2.5-coder:7b
```

Download the model inside the Ollama container:

```powershell
docker exec ollama ollama pull qwen2.5-coder:7b
```

Verify that the model is available:

```powershell
docker exec ollama ollama list
```

## Create a Virtual Environment

Create a Python virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Install Python Dependencies

Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

The project uses:

- pytest
- requests

## API Specification

The file:

```text
api_spec.md
```

contains the API specification used for test generation.

The specification describes three test scenarios for JSONPlaceholder:

1. GET `/posts/1`
2. GET `/posts?userId=1`
3. POST `/posts`

## Prompt

The file:

```text
prompt.txt
```

contains instructions for the Ollama model.

The prompt requires the model to generate exactly three API autotests using Python 3, Pytest, and Requests.

The API specification is automatically inserted into the prompt by `generate_tests.py`.

## Generate API Tests

Run:

```powershell
python generate_tests.py
```

The script:

1. reads `prompt.txt`;
2. reads `api_spec.md`;
3. sends the complete prompt to Ollama;
4. receives generated Python code;
5. removes Markdown code fences if the model adds them;
6. saves the generated tests to:

```text
tests/test_posts.py
```

## Run the Tests

Run:

```powershell
pytest -v
```

Expected result:

```text
tests/test_posts.py::test_get_post_by_id PASSED
tests/test_posts.py::test_filter_posts_by_user_id PASSED
tests/test_posts.py::test_create_post PASSED

3 passed
```

## Generated Tests

The generated test suite contains exactly three tests:

### Test 1

GET `/posts/1`

Checks:

- HTTP status code is 200;
- response contains `userId`, `id`, `title`, and `body`;
- `id` equals 1;
- response field types are correct.

### Test 2

GET `/posts?userId=1`

Checks:

- HTTP status code is 200;
- response is a list;
- the list is not empty;
- every returned post has `userId = 1`.

### Test 3

POST `/posts`

Checks:

- HTTP status code is 201;
- response contains `title`, `body`, `userId`, and `id`;
- returned values match the request;
- response field types are correct.

## Note

JSONPlaceholder simulates write operations.

The POST request returns a successful response and a generated ID, but the created resource is not permanently stored on the server.