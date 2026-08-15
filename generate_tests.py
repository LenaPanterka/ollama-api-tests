from pathlib import Path

import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5-coder:7b"

PROMPT_FILE = Path("prompt.txt")
API_SPEC_FILE = Path("api_spec.md")
OUTPUT_FILE = Path("tests/test_posts.py")

def clean_generated_code(test_code: str) -> str:
    test_code = test_code.strip()

    if test_code.startswith("```python"):
        test_code = test_code[len("```python"):].lstrip()
    elif test_code.startswith("```"):
        test_code = test_code[3:].lstrip()

    if test_code.endswith("```"):
        test_code = test_code[:-3].rstrip()

    return test_code


def read_file(file_path: Path) -> str:
    return file_path.read_text(encoding="utf-8")


def build_prompt() -> str:
    prompt_template = read_file(PROMPT_FILE)
    api_spec = read_file(API_SPEC_FILE)

    return prompt_template.replace("{{API_SPEC}}", api_spec)


def generate_tests(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
        },
        timeout=300,
    )

    response.raise_for_status()

    result = response.json()

    return result["response"].strip()


def save_tests(test_code: str) -> None:
    OUTPUT_FILE.write_text(test_code, encoding="utf-8")


def main() -> None:
    print("Generating API tests with Ollama...")

    prompt = build_prompt()
    test_code = generate_tests(prompt)
    test_code = clean_generated_code(test_code)
    save_tests(test_code) 

    print(f"Tests saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()