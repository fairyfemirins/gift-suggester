# Gift Suggester

## Overview
A **web-based tool** for personalized gift ideas based on the recipient's interests, occasion, and budget.
- **Filters:** Category, occasion, and price range.
- **AI-Powered:** Mock LLM for creative suggestions.
- **User-Friendly:** Simple interface for quick results.

## Technical Architecture
- **Backend:** Flask + SQLite.
- **Frontend:** HTML/CSS/JS + Bootstrap.
- **Database:** SQLite (for gift ideas and user preferences).

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/fairyfemirins/gift-suggester.git
   cd gift-suggester
   ```
2. Install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```
4. Open `http://localhost:5016` in your browser.

## Usage
- Select a category, occasion, and price range.
- Click "Suggest Gifts" to see personalized ideas.

## License
MIT License.