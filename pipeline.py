"""
pipeline.py
Core pipeline:
  1. Gemini Vision  → analyse the crop image
  2. ChromaDB RAG   → retrieve relevant knowledge chunks
  3. Open-Meteo     → fetch current weather for farmer's location
  4. Gemini LLM     → generate grounded diagnosis + treatment advice
"""

import os
import base64
import httpx
from google import genai
from google.genai import types
import chromadb
from chromadb.utils import embedding_functions
from dotenv import load_dotenv

load_dotenv()

# ─── Configuration ───────────────────────────────────────────────────────────
GEMINI_API_KEY   = os.getenv("GEMINI_API_KEY")
CHROMA_PATH      = "./chroma_db"
COLLECTION_NAME  = "agriculture_knowledge"
EMBED_MODEL      = "all-MiniLM-L6-v2"
GEMINI_MODEL     = "gemini-2.0-flash"
TOP_K            = 4          # chunks to retrieve

# ─── Clients (initialised once) ──────────────────────────────────────────────
_gemini_client = None
_chroma_collection = None


def _get_gemini():
    global _gemini_client
    if _gemini_client is None:
        _gemini_client = genai.Client(api_key=GEMINI_API_KEY)
    return _gemini_client


def _get_collection():
    global _chroma_collection
    if _chroma_collection is None:
        ef = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=EMBED_MODEL
        )
        client = chromadb.PersistentClient(path=CHROMA_PATH)
        _chroma_collection = client.get_collection(
            name=COLLECTION_NAME, embedding_function=ef
        )
    return _chroma_collection


# ─── Step 1: Vision Analysis ─────────────────────────────────────────────────
def analyze_image(image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
    """Send image to Gemini Vision and get a description of crop condition."""
    client = _get_gemini()
    prompt = (
        "You are an expert agronomist. Carefully examine this crop image and describe:\n"
        "1. The crop type (if identifiable)\n"
        "2. Visible symptoms: leaf color changes, spots, lesions, wilting, discoloration, "
        "pest presence, deformations, or any abnormalities\n"
        "3. The location of symptoms (upper/lower leaves, stems, fruits, roots if visible)\n"
        "4. Estimated severity (mild / moderate / severe)\n"
        "Be specific and concise. If the image is unclear or not a crop, state that."
    )
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
            types.Part.from_text(text=prompt),
        ],
    )
    return response.text.strip()


# ─── Step 2: RAG Retrieval ───────────────────────────────────────────────────
def retrieve_chunks(query: str, n_results: int = TOP_K) -> list[dict]:
    """Query ChromaDB and return top-K relevant knowledge chunks."""
    collection = _get_collection()
    results = collection.query(
        query_texts=[query],
        n_results=n_results,
        include=["documents", "metadatas", "distances"],
    )
    chunks = []
    for doc, meta, dist in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        chunks.append(
            {
                "content": doc,
                "title": meta.get("title", ""),
                "source": meta.get("source", ""),
                "category": meta.get("category", ""),
                "relevance": round(1 - dist, 3),   # cosine similarity
            }
        )
    return chunks


# ─── Step 3: Weather ─────────────────────────────────────────────────────────
def get_weather(location: str) -> dict:
    """Fetch current weather for a location using Open-Meteo (free, no API key)."""
    try:
        # 1. Geocode the location
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_resp = httpx.get(geo_url, params={"name": location, "count": 1}, timeout=8)
        geo_data = geo_resp.json()

        if not geo_data.get("results"):
            return {"error": f"Location '{location}' not found."}

        result = geo_data["results"][0]
        lat, lon = result["latitude"], result["longitude"]
        city_name = result.get("name", location)
        country   = result.get("country", "")

        # 2. Fetch current weather
        wx_url = "https://api.open-meteo.com/v1/forecast"
        wx_resp = httpx.get(
            wx_url,
            params={
                "latitude":  lat,
                "longitude": lon,
                "current":   (
                    "temperature_2m,relative_humidity_2m,precipitation,"
                    "weather_code,wind_speed_10m"
                ),
                "timezone": "auto",
            },
            timeout=8,
        )
        wx = wx_resp.json()["current"]

        code = wx.get("weather_code", 0)
        description = _wmo_description(code)

        return {
            "city":        f"{city_name}, {country}",
            "temperature": f"{wx['temperature_2m']} °C",
            "humidity":    f"{wx['relative_humidity_2m']} %",
            "precipitation": f"{wx['precipitation']} mm",
            "wind_speed":  f"{wx['wind_speed_10m']} km/h",
            "condition":   description,
        }
    except Exception as e:
        return {"error": str(e)}


def _wmo_description(code: int) -> str:
    """Map WMO weather code to human-readable description."""
    wmo_map = {
        0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
        45: "Foggy", 48: "Icy fog",
        51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
        61: "Light rain", 63: "Moderate rain", 65: "Heavy rain",
        71: "Light snow", 73: "Moderate snow", 75: "Heavy snow",
        80: "Light showers", 81: "Moderate showers", 82: "Heavy showers",
        95: "Thunderstorm", 99: "Thunderstorm with hail",
    }
    return wmo_map.get(code, f"Weather code {code}")


# ─── Step 4: Final Diagnosis ──────────────────────────────────────────────────
def generate_diagnosis(
    user_query: str,
    image_description: str,
    chunks: list[dict],
    weather: dict,
) -> dict:
    """Call Gemini LLM with all context and return structured diagnosis."""

    # Build context string from retrieved chunks
    context_parts = []
    for i, chunk in enumerate(chunks, 1):
        context_parts.append(
            f"[Source {i}] {chunk['title']} ({chunk['source']})\n{chunk['content']}"
        )
    context_str = "\n\n---\n\n".join(context_parts)

    # Build weather string
    if "error" in weather:
        weather_str = f"Weather data unavailable: {weather['error']}"
    else:
        weather_str = (
            f"Location: {weather['city']}\n"
            f"Temperature: {weather['temperature']}  |  Humidity: {weather['humidity']}\n"
            f"Precipitation: {weather['precipitation']}  |  Wind: {weather['wind_speed']}\n"
            f"Condition: {weather['condition']}"
        )

    prompt = f"""You are an expert agronomist and plant pathologist providing diagnosis to a farmer.

## FARMER'S QUERY
{user_query}

## IMAGE ANALYSIS (from visual inspection)
{image_description if image_description else "No image provided."}

## CURRENT WEATHER AT FARM LOCATION
{weather_str}

## RETRIEVED KNOWLEDGE BASE (use ONLY this for your diagnosis)
{context_str}

---

Based ONLY on the knowledge base above, the image analysis, and the weather context, provide:

1. **DIAGNOSIS**: The most likely problem(s) — disease, pest, or nutritional issue.
2. **CONFIDENCE**: High / Medium / Low — and explain briefly why.
3. **WEATHER RELEVANCE**: How current weather conditions relate to this problem.
4. **SEVERITY**: Mild / Moderate / Severe — based on symptoms described.
5. **TREATMENT PLAN**: Step-by-step practical treatment, starting with the most urgent action.
6. **PREVENTION**: 2-3 key prevention tips for the future.
7. **SOURCES USED**: List the knowledge source(s) you relied on.

IMPORTANT:
- If you cannot confidently diagnose from the available information, say so clearly.
- Do not invent information not present in the knowledge base.
- Use simple language a farmer can understand.
- Format your response in clean Markdown with the headings above.
"""

    client = _get_gemini()
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[types.Part.from_text(text=prompt)],
        config=types.GenerateContentConfig(
            temperature=0.3,    # low temperature = factual, grounded
            max_output_tokens=1500,
        ),
    )

    return {
        "diagnosis_text": response.text.strip(),
        "sources": [
            {"title": c["title"], "source": c["source"], "relevance": c["relevance"]}
            for c in chunks
        ],
        "weather": weather,
        "image_analysis": image_description,
    }


# ─── Main Pipeline Function ───────────────────────────────────────────────────
def run_pipeline(
    user_query: str,
    location: str,
    image_bytes: bytes | None = None,
    image_mime: str = "image/jpeg",
) -> dict:
    """
    Full pipeline:
    image → vision → retrieve → weather → diagnosis
    """
    # Step 1: Vision (if image provided)
    image_description = ""
    if image_bytes:
        image_description = analyze_image(image_bytes, image_mime)

    # Step 2: Build retrieval query from user text + image description
    combined_query = user_query
    if image_description:
        combined_query = f"{user_query}\n{image_description}"

    # Step 3: Retrieve knowledge chunks
    chunks = retrieve_chunks(combined_query)

    # Step 4: Weather
    weather = get_weather(location) if location.strip() else {"error": "No location provided"}

    # Step 5: Generate final diagnosis
    result = generate_diagnosis(user_query, image_description, chunks, weather)
    return result
