# StoryLens — Serial fiction editorial research prototype

StoryLens gives feedback on an opening or episode using ten narrative criteria. It compares the submitted passage to relevant, page-specific **paraphrased scene cards** from five book uploads and shows the card ID, work and PDF page. Scores are subjective editorial judgments, not reader-retention predictions.

## Start on Windows

1. Extract the ZIP into a new folder. Double-click `START_STORYLENS.bat`.
2. Enter your Madeye API base URL (ask your administrator), **replacement** API key, account name and email when prompted. The key is visible as you type; do this privately. They are set in that command window, not written to a config file.
3. Keep the window open. Visit http://127.0.0.1:8000. Paste a chapter excerpt or upload a UTF-8 .txt file (up to 30,000 characters), select AI comparison, and submit.
4. Close the window or press Ctrl+C when finished. If Madeye is unreachable, use the company VPN if required. Ask your administrator about API access and the configured model (`gemini-3.8-flash`) if needed.

This app does not contain an API key. Never post keys or commit them to GitHub. Rotate a key shared in a chat. You can set `MADEYE_MODEL` before starting if your administrator supplies another supported model. Requires Python 3; no pip install is needed for the app. A live Madeye request has not been tested here.

## Privacy and reference set

AI mode sends your submitted excerpt, optional context, 25 paraphrased reference cards, account email and Madeye account name to Madeye; Madeye may send the material to the model provider. Only submit material you are permitted to share under your organization's policy. The app does not intentionally save manuscripts; the provider's retention rules may differ.

The 25 AI-drafted, unreviewed cards use five selected pages per book and identify the original PDF page. The source books are in reference_pdfs/ for checking the cards; the app does not read them automatically. They are not a representative sample, reader data, or whole-book analysis. They cover mostly fantasy/mystery and should not be generalized to all genres. The app checks whether the AI's reference ID exists and is tagged for that criterion; this does not verify its interpretation. It also checks that the quoted evidence appears in your excerpt; this does not validate the recommendation. An author may legitimately choose a different technique.

## Evaluation and development

See `EVALUATION_PLAN.md` for a proposed blind comparison with generic prompting and human editorial ratings. No such evaluation has been completed. The model has not been fine-tuned. Run `python -m unittest discover -s tests -v` to test local flows using a mock AI response. Before sharing publicly, confirm all rights for any included examples, and never publish manuscript files or credentials.
