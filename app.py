"""
WhatsApp AI Website Generator
ElevateBox Internship Task - Main Application Entry Point
"""

import os
import logging
from flask import Flask
from dotenv import load_dotenv

# Load environment variables
#load_dotenv()
load_dotenv(override=True)
import os
print("NETLIFY:", os.getenv("NETLIFY_AUTH_TOKEN"))
print("TWILIO SID:", os.getenv("TWILIO_ACCOUNT_SID"))
print("TWILIO TOKEN:", os.getenv("TWILIO_AUTH_TOKEN"))
# Configure logging
logging.basicConfig(
    level=logging.INFO if not os.getenv("DEBUG") else logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def create_app():
    """Application factory."""
    app = Flask(__name__)
    @app.route("/")
    def home():
     return "WhatsApp AI Website Generator is running 🚀"
    #@app.route("/webhook", methods=["POST"])
    #def webhook():
     #return "OK"
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-change-me")

    # Register blueprints
    from src.whatsapp.webhook import whatsapp_bp
    app.register_blueprint(whatsapp_bp)

    @app.route("/health")
    def health():
        return {"status": "ok", "service": "whatsapp-website-generator"}

    logger.info("WhatsApp AI Website Generator started ✅")
    return app


if __name__ == "__main__":
    import os
    print("SID:", os.getenv("TWILIO_ACCOUNT_SID"))
    print("TOKEN:", os.getenv("TWILIO_AUTH_TOKEN"))
    app = create_app()
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
