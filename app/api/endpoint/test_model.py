import google.generativeai as genai
from app.core.config import Settings
settings = Settings()
genai.configure(api_key=settings.GEMINI_API_KEY)

models = genai.list_models()
for m in models:
    print(m.name, m.supported_generation_methods)

#python -m app.api.endpoint.test_model
