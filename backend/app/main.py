from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.ai_engine import SalesAI

app = FastAPI(title="Smart Inventory AI API")

# রিক্রুটাররা CORS হ্যান্ডেল করা দেখলে বুঝবে তুমি রিয়েল-ওয়ার্ল্ড সিকিউরিটি জানো
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # প্রোডাকশনে এখানে তোমার ফ্রন্টএন্ড ইউআরএল দিবে
    allow_methods=["*"],
    allow_headers=["*"],
)

# ডামি ডেটা (পরে এটি ডাটাবেস থেকে আসবে)
mock_sales_data = [
    {"date": "2026-03-10", "sales": 120},
    {"date": "2026-03-11", "sales": 135},
    {"date": "2026-03-12", "sales": 150},
    {"date": "2026-03-13", "sales": 145},
    {"date": "2026-03-14", "sales": 160},
]

@app.get("/")
def read_root():
    return {"message": "Welcome to Smart Inventory AI API"}

@app.get("/api/predict/{product_id}")
async def get_prediction(product_id: int):
    # এখানে AI Engine কল করা হচ্ছে
    prediction = SalesAI.predict_next_day_sales(mock_sales_data)
    
    return {
        "product_id": product_id,
        "next_day_predicted_sales": prediction,
        "status": "Success",
        "trend": "Upward" if prediction > mock_sales_data[-1]['sales'] else "Downward"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)