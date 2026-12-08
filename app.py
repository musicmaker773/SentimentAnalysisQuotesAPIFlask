from flask import Flask, jsonify
import requests
from textblob import TextBlob
from bs4 import BeautifulSoup
from flask_cors import CORS
import random
import os

app = Flask(__name__)
CORS(app)

@app.route("/")
def quote():
  # Grab text from quotes web page
  data = requests.get("http://quotes.toscrape.com/tag/inspirational/")
  data_scraping = BeautifulSoup(data.content, "html.parser")
  spans = data_scraping.select(".text")

  # Select a random quote
  random_quote = random.choice(spans).text

  # Perform sentiment analysis on the selected quote
  quote = TextBlob(random_quote)
  quote_score = round(quote.sentiment.polarity, 2)

  # Create a response dictionary with the quote and sentiment analysis
  response = f"Quote: {random_quote}\nSentiment Analysis: {quote_score}"

  # Return the response as JSON
  return response

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
