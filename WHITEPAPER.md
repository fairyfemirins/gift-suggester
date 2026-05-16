# White Paper: AI-Powered Personalized Gift Suggester

## Problem Statement
People struggle to find **thoughtful, personalized gifts** for their loved ones. Commercial platforms (e.g., Amazon, Etsy) offer generic suggestions that lack personalization and creativity.

## Solution
A **web-based tool** that:
- Suggests **personalized gift ideas** based on the recipient's interests, occasion, and budget.
- Uses **mock AI** for creative suggestions (extendable with LLMs like OpenAI or Hugging Face).
- Provides a **simple, user-friendly interface** for quick results.

## Design Decisions
1. **Flask + SQLite:** Lightweight, easy to deploy, and scalable for small datasets.
2. **Mock AI:** Initial implementation uses random suggestions for simplicity.
3. **Responsive Frontend:** Works on mobile and desktop.
4. **Extensible:** Designed to integrate with LLM APIs for smarter suggestions.

## Future Work
- **LLM Integration:** Use OpenAI or Hugging Face for smarter suggestions.
- **Wishlist Integration:** Sync with Amazon or Etsy wishlists.
- **Price Comparison:** Show real-time prices from multiple retailers.

## Conclusion
This app fills a gap for **personalized, creative gift ideas** by combining **user preferences** with **AI-powered suggestions**.