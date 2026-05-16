# Tutorial: Reproducible Setup for Gift Suggester

## Prerequisites
- Python 3.10+
- Git

## Step-by-Step Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/fairyfemirins/gift-suggester.git
   cd gift-suggester
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install flask
   ```

4. **Run the app:**
   ```bash
   python app.py
   ```

5. **Access the app:**
   Open `http://localhost:5016` in your browser.

## Testing the App
1. Select a **category** (e.g., "Electronics").
2. Select an **occasion** (e.g., "Birthday").
3. Set a **price range** (e.g., "$50 - $100").
4. Click "Suggest Gifts" to see results.

## Troubleshooting
- **Port already in use:** Change the port in `app.py` (e.g., `port=5017`).
- **No results:** Ensure the filters match the mock data (e.g., "Birthday" for occasion).