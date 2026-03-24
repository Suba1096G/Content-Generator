import os
import random
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Import our logic (assuming it's in the same directory or we refactor it)
# For now, I'll keep the logic in this file for simplicity as it's a small project
# and move it to a class structure.

load_dotenv()

app = Flask(__name__)
CORS(app)

# -----------------------------
# N-GRAM MODEL & LOGIC
# -----------------------------
class NGramModel:
    def __init__(self, n=3):
        self.n = n
        self.model = {}

    def train(self, text):
        words = text.split()
        for i in range(len(words) - self.n):
            key = tuple(words[i:i+self.n])
            next_word = words[i+self.n]
            if key not in self.model:
                self.model[key] = []
            self.model[key].append(next_word)

    def generate(self, seed, length=20):
        words = seed.split()
        for _ in range(length):
            key = tuple(words[-self.n:])
            if key in self.model:
                next_word = random.choice(self.model[key])
                if len(words) > 2 and next_word == words[-1]:
                    continue
                words.append(next_word)
            else:
                break
        return " ".join(words)

def load_and_train():
    try:
        with open("data.txt", "r") as f:
            lines = f.read().lower().split("\n")
        random.shuffle(lines)
        text = " ".join(lines)
        model = NGramModel(n=3)
        model.train(text)
        return model
    except FileNotFoundError:
        print("Warning: data.txt not found. Model will be empty.")
        return NGramModel(n=3)

# Global model instance
model = load_and_train()

# Utilities from original app.py
def generate_hook(tone):
    hooks = {
        "funny": ["Okay wait 😂", "Be honest...", "You’re gonna love this 😏"],
        "emotional": ["Hey, quick question 👀", "Let’s be honest for a second...", "You deserve better ❤️", "This might hit you..."],
        "professional": ["Here’s something important:", "Let’s talk results.", "A better solution starts here."],
        "casual": ["Hey there!", "So here’s the thing...", "You should try this 👇"]
    }
    return random.choice(hooks.get(tone, ["Hey!"]))

def generate_problem(keyword):
    problems = [f"Struggling to stay {keyword} consistently?", f"Finding it hard to maintain a {keyword} lifestyle?", f"Why is staying {keyword} so challenging?", f"Tried everything but still not feeling {keyword}?"]
    return random.choice(problems)

def generate_solution(brand, keyword):
    solutions = [
        f"We created a {brand} that helps you become {keyword} naturally — simple, effective, and made for real results.",
        f"Our {brand} is designed to help you achieve {keyword} without complicated routines.",
        f"This {brand} focuses on real results so you can finally become {keyword}.",
        f"With the right approach, becoming {keyword} is easier than you think — and that’s exactly what our {brand} does."
    ]
    return random.choice(solutions)

def generate_features(brand):
    feature_map = {
        "fitness": ["✔️ Improves strength", "✔️ Boosts stamina", "✔️ Builds healthy habits"],
        "skincare": ["✔️ Gentle on skin", "✔️ Hydrates and nourishes", "✔️ Visible glow in weeks"],
        "food": ["✔️ Fresh ingredients", "✔️ Delicious taste", "✔️ Quick delivery"],
        "business": ["✔️ Increases productivity", "✔️ Drives growth", "✔️ Improves strategy"]
    }
    for key in feature_map:
        if key in brand:
            return "\n".join(random.sample(feature_map[key], 3))
    return "✔️ High quality\n✔️ Trusted\n✔️ Effective"

def generate_cta(keyword):
    ctas = [f"If you're ready to be {keyword}, this is your moment 😉", f"Start your journey to {keyword} today 💪", f"Now’s the time to become {keyword}.", f"Take the first step towards being {keyword} today."]
    return random.choice(ctas)

def generate_hashtags(keyword, brand, tone):
    keyword_tag = "#" + keyword.replace(" ", "")
    brand_tags = {"skincare": ["#skincare", "#beauty", "#glow"], "fitness": ["#fitness", "#health", "#workout"], "food": ["#food", "#foodie", "#yummy"], "business": ["#business", "#success", "#marketing"]}
    tone_tags = {"funny": ["#fun", "#lol"], "emotional": ["#selflove", "#motivation"], "professional": ["#branding", "#strategy"], "casual": ["#lifestyle"]}
    selected_brand = []
    for key in brand_tags:
        if key in brand: selected_brand = brand_tags[key]
    selected_tone = tone_tags.get(tone, [])
    return " ".join(selected_brand + selected_tone + [keyword_tag])

def generate_full_content(tone, brand, platform, keyword):
    hook = generate_hook(tone)
    problem = generate_problem(keyword)
    solution = generate_solution(brand, keyword)
    features = generate_features(brand)
    cta = generate_cta(keyword)
    hashtags = generate_hashtags(keyword, brand, tone)
    
    return f"{hook}\n\n{problem}\n\n{solution}\n\n✨ What you’ll love:\n{features}\n\n{cta}\n\n{hashtags}"

# -----------------------------
# API ENDPOINTS
# -----------------------------
@app.route('/api/generate', methods=['POST'])
def generate_api():
    data = request.json
    tone = data.get('tone', 'professional').lower()
    brand = data.get('brand', 'brand').lower()
    platform = data.get('platform', 'instagram').lower()
    keyword = data.get('keyword', 'results').lower()

    ad_a = generate_full_content(tone, brand, platform, keyword)
    # Generate a variation with a different tone
    alt_tone = random.choice(["casual", "emotional", "funny", "professional"])
    ad_b = generate_full_content(alt_tone, brand, platform, keyword)

    return jsonify({
        'version_a': ad_a,
        'version_b': ad_b
    })

@app.route('/api/publish', methods=['POST'])
def publish_api():
    from instagram_utils import auto_publish_image
    data = request.json
    access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    image_url = data.get('image_url')
    caption = data.get('caption')

    if not access_token:
        return jsonify({'error': 'Access token not found in .env'}), 400
    if not image_url:
        return jsonify({'error': 'Image URL is required'}), 400

    success, result = auto_publish_image(access_token, image_url, caption)
    if success:
        return jsonify({'success': True, 'post_id': result})
    else:
        # Return the actual error from Instagram so the user knows what's wrong
        return jsonify({'error': result}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)