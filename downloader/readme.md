# Downloader – Instagram Video Fetcher

This subproject is responsible for downloading Instagram videos whose URLs are provided by a FastAPI service and, once the process completes successfully, notifying the API to delete those records from the database.

The project is designed to be executed locally or from GitHub Actions as part of an automated pipeline.

---

## Project location

This project lives inside the main repository under the following path:

/downloader

All commands below must be executed from inside the `downloader` directory.

---

## Setup instructions

### 1. Enter the downloader directory

cd downloader

---

### 2. Create a virtual environment

python3.11 -m venv env

---

### 3. Activate the virtual environment

source env/bin/activate

---

### 4. Install dependencies

pip install -r requirements.txt

---

### 5. Configure environment variables

Create a `.env` file inside the `downloader` directory with the required variables
(API URLs, tokens, Instagram username, etc).

This file must NOT be committed to version control.

---

### 6. First-time Instagram login (session creation)

If this is the first time running the project, generate an Instagram session file:

instaloader -l <instagram_username> --sessionfile ./instaloader_session

This will prompt for your Instagram credentials and create a reusable local session file.

---

### 7. Run the downloader

python main.py

This command executes the full workflow:
- Fetch Instagram URLs from the API
- Download the videos
- Delete processed records via the API

---

## Notes

- The Instagram session file must not be committed to GitHub
- The `.env` file must not be committed to GitHub
- When running in GitHub Actions, secrets must be provided via GitHub Secrets
- This project is intended to be one stage in a larger automated workflow
- If you need to pass the Instaloader session file as a GitHub Actions secret, you must first convert it to Base64.
  Run the following command from the `downloader` directory:
```bash
base64 -i instaloader_davidljdev -o instaloader_davidljdev.b64
```

