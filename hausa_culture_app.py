
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Hausa Heritage Explorer</title>
    <style>
      body { font-family: system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial; margin:0; padding:0; background:#fafafa; color:#111; }
      header { background:linear-gradient(90deg,#3b82f6,#06b6d4); color:white; padding:1rem; }
      nav a { color:white; margin-right:1rem; text-decoration:none; font-weight:600; }
      .container { max-width:900px; margin:1.5rem auto; background:white; padding:1.25rem; border-radius:12px; box-shadow:0 6px 18px rgba(10,10,10,0.06); }
      .card { padding:0.75rem; border:1px solid #eee; border-radius:8px; margin-bottom:0.75rem; }
      footer { text-align:center; color:#666; font-size:0.9rem; margin:1rem 0; }
      .proverb { font-style:italic; }
      .btn { display:inline-block; padding:0.4rem 0.75rem; border-radius:8px; background:#3b82f6; color:white; text-decoration:none; }
      .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:0.75rem; }
    </style>
  </head>
  <body>
    <header>
      <div style="max-width:1100px;margin:0 auto;">
        <h1>Hausa Heritage Explorer</h1>
        <nav>
          <a href=\"{{ url_for('home') }}\">Home</a>
          <a href=\"{{ url_for('proverbs') }}\">Proverbs</a>
          <a href=\"{{ url_for('music') }}\">Music</a>
          <a href=\"{{ url_for('fashion') }}\">Fashion</a>
          <a href=\"{{ url_for('stories') }}\">Stories</a>
        </nav>
      </div>
    </header>

    <div class=\"container\">
      {% block content %}{% endblock %}
    </div>

    <footer>
      Built as a demo for Code-the-Culture — Hausa track.
    </footer>
  </body>
</html>
\"\"\"

HOME = \"\"\"
{% extends "base" %}
{% block content %}
  <h2>Welcome</h2>
  <p>This app is a prototype to showcase Hausa culture using digital storytelling and simple web tech. Use the links above to explore proverbs, music, fashion and folktales.</p>
  <div class=\"grid\">
    <div class=\"card\">
      <h3>Language & Proverbs</h3>
      <p>Short lessons and audio pronunciations (sample text & placeholders).</p>
      <a class=\"btn\" href=\"{{ url_for('proverbs') }}\">Explore Proverbs</a>
    </div>
    <div class=\"card\">
      <h3>Music & Instruments</h3>
      <p>Descriptions of traditional instruments like <strong>kalangu</strong>, <strong>goje</strong>, <strong>kakaki</strong>.</p>
      <a class=\"btn\" href=\"{{ url_for('music') }}\">Hear Music</a>
    </div>
    <div class=\"card\">
      <h3>Fashion & Art</h3>
      <p>View Hausa attire, caps, henna patterns, and an interactive color/embroidery mockup.</p>
      <a class=\"btn\" href=\"{{ url_for('fashion') }}\">See Fashion</a>
    </div>
    <div class=\"card\">
      <h3>Stories</h3>
      <p>Animated folktales and short text-based story corner (subtitled).</p>
      <a class=\"btn\" href=\"{{ url_for('stories') }}\">Read Stories</a>
    </div>
  </div>
{% endblock %}
\"\"\"

PROVERBS = \"\"\"
{% extends "base" %}
{% block content %}
  <h2>Hausa Proverbs (Misalai)</h2>
  <p>Proverbs are an important way Hausa elders pass wisdom. Below are examples with translations and notes.</p>
  <div class=\"card\">
    <p class=\"proverb\">\"Komai nisan jifa, ƙasa zai faɗi.\"</p>
    <p><strong>English:</strong> No matter how far you throw, it will land on the ground. <em>(Everything returns to where it belongs.)</em></p>
  </div>
  <div class=\"card\">
    <p class=\"proverb\">\"Gani ya kori ji.\"</p>
    <p><strong>English:</strong> Seeing drives away hearing. <em>(Seeing is believing.)</em></p>
  </div>
  <div class=\"card\">
    <p class=\"proverb\">\"Tafi da hankali, ka dawo lafiya.\"</p>
    <p><strong>English:</strong> Go with care and return safely.</p>
  </div>
  <p>Tip: Record elders pronouncing these and replace the audio placeholders with real clips to increase authenticity.</p>
{% endblock %}
\"\"\"

MUSIC = \"\"\"
{% extends "base" %}
{% block content %}
  <h2>Music & Instruments</h2>
  <p>Traditional instruments:</p>
  <ul>
    <li><strong>Kalangu:</strong> Talking drum used in ceremonies.</li>
    <li><strong>Goje:</strong> A single-stringed bowed instrument.</li>
    <li><strong>Kakaki:</strong> Long ceremonial trumpet.</li>
  </ul>
  <div class=\"card\">
    <h3>Sample Tracks (placeholders)</h3>
    <p>Below are placeholders. Replace the <em>src</em> values with real audio file paths or URLs.</p>
    <p><audio controls><source src=\"/static/audio/kalangu_sample.mp3\" type=\"audio/mpeg\">Your browser does not support the audio element.</audio></p>
    <p style=\"color:#666; font-size:0.9rem;\">If running locally, put mp3 files under a <code>static/audio</code> folder.</p>
  </div>
{% endblock %}
\"\"\"

FASHION = \"\"\"
{% extends "base" %}
{% block content %}
  <h2>Fashion & Textile Patterns</h2>
  <p>Hausa fashion includes <strong>Babban Riga</strong>, <strong>Jalabiya</strong>, embroidered caps (Zanna cap), and henna art.</p>
  <div class=\"card\">
    <h3>Create a Cap Design (demo)</h3>
    <p>This is a simple textual "design mockup" you can expand into drag-drop UI using JS frameworks.</p>
    <pre>Cap style: Zanna\nColors: Navy, Gold\nPattern: Geometric embroidery inspired by Kano motifs</pre>
  </div>
  <div class=\"card\">
    <h3>Henna & Body Art</h3>
    <p>Henna patterns often feature symmetrical geometry and floral motifs for celebrations like weddings.</p>
  </div>
{% endblock %}
\"\"\"

STORIES = \"\"\"
{% extends "base" %}
{% block content %}
  <h2>Story Corner</h2>
  <p>Short folktale (excerpt).</p>
  <div class=\"card\">
    <h3>The Clever Spider (Gizo-gizo)</h3>
    <p>Gizo-gizo was small, but with great wit. One day he... (expand this into an animated scene or audio narration.)</p>
    <p><strong>Note:</strong> Add Hausa audio and English subtitles for accessibility.</p>
  </div>
{% endblock %}
\"\"\"

# Template map for render_template_string
TEMPLATES = {
    'base': BASE_TEMPLATE,
    'home.html': HOME,
    'proverbs.html': PROVERBS,
    'music.html': MUSIC,
    'fashion.html': FASHION,
    'stories.html': STORIES
}

@app.context_processor
def inject_templates():
    # Expose templates mapping to the Jinja environment so we can extend "base"
    return dict()

def render(tpl_name, **ctx):
    # Render by injecting the base template and the chosen page template.
    base = TEMPLATES['base']
    page = TEMPLATES[tpl_name]
    combined = {'base': base, tpl_name: page}
    # Jinja expects the base template named 'base', we pass both strings and let Flask handle them.
    return render_template_string('{% include "base" %}' + '\\n' + page, **ctx, **combined)

@app.route('/')
def home():
    return render('home.html')

@app.route('/proverbs')
def proverbs():
    return render('proverbs.html')

@app.route('/music')
def music():
    return render('music.html')

@app.route('/fashion')
def fashion():
    return render('fashion.html')

@app.route('/stories')
def stories():
    return render('stories.html')

if __name__ == '__main__':
    print(\"Starting Hausa Heritage Explorer app...\\nRun the server and open http://127.0.0.1:5000 in your browser.\")
    app.run(debug=True)
