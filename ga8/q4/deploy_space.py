from pathlib import Path

from huggingface_hub import HfApi, upload_folder


SPACE_NAME = "tds-sentiment-api-ga8-q4"
ROOT = Path(__file__).parent


def main():
    api = HfApi()
    user = api.whoami()["name"]
    repo_id = f"{user}/{SPACE_NAME}"

    api.create_repo(
        repo_id=repo_id,
        repo_type="space",
        space_sdk="docker",
        exist_ok=True,
    )

    upload_folder(
        repo_id=repo_id,
        repo_type="space",
        folder_path=str(ROOT),
        ignore_patterns=[
            "__pycache__",
            ".git",
            ".venv",
            ".env",
            ".cache",
            "deploy_space.py",
            "solution.md",
        ],
        commit_message="Deploy sentiment analysis FastAPI Space",
    )

    space_slug = repo_id.replace("/", "-")
    print(f"https://{space_slug}.hf.space")


if __name__ == "__main__":
    main()
