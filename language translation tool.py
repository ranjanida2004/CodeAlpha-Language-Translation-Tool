import gradio as gr
from deep_translator import GoogleTranslator

# --------------------------------------
# Function to perform translation
# --------------------------------------
def translate_text(text, source_lang, target_lang):
    try:
        if not text.strip():
            return "⚠️ Please enter some text."

        translated = GoogleTranslator(
            source=source_lang,
            target=target_lang
        ).translate(text)

        return translated

    except Exception as e:
        return f"Error: {str(e)}"


# --------------------------------------
# Supported Languages Dictionary
# --------------------------------------
languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Malayalam": "ml",
    "Telugu": "te",
    "Kannada": "kn"
}

# --------------------------------------
# Gradio UI
# --------------------------------------
with gr.Blocks(theme=gr.themes.Soft()) as app:
    
    gr.Markdown("# 🌍 AI Language Translation Tool")
    gr.Markdown("Translate text between multiple languages using Google Translator API.")
    
    with gr.Row():
        source_dropdown = gr.Dropdown(
            choices=list(languages.keys()),
            value="English",
            label="Source Language"
        )
        
        target_dropdown = gr.Dropdown(
            choices=list(languages.keys()),
            value="Hindi",
            label="Target Language"
        )

    input_text = gr.Textbox(
        lines=5,
        placeholder="Enter text to translate...",
        label="Input Text"
    )

    translate_button = gr.Button("🔄 Translate")

    output_text = gr.Textbox(
        lines=5,
        label="Translated Text"
    )

    # Button Click Action
    translate_button.click(
        fn=lambda text, src, tgt: translate_text(
            text,
            languages[src],
            languages[tgt]
        ),
        inputs=[input_text, source_dropdown, target_dropdown],
        outputs=output_text
    )

    gr.Markdown("✨ Developed using Python & Gradio")

# --------------------------------------
# Run the App
# --------------------------------------
if __name__ == "__main__":
    app.launch()
