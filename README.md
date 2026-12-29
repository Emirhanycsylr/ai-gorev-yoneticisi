# AI Görev Yöneticisi

Python, FastAPI, SQLite, Gemini AI ve React + TypeScript kullanılarak geliştirilmiş Full-Stack görev yönetimi uygulaması.

## Özellikler
- Görev ekleme, listeleme, tamamlama ve silme (Tam CRUD)
- Filtreleme (`Tümü` / `Yapılacak` / `Bitti`) ve canlı sayaç
- SQLite veritabanı (`id` tabanlı, parametreli SQL sorguları)
- Google Gemini API ile akıllı görev önceliklendirme önerisi

## Teknolojiler
- **Backend:** Python, FastAPI, SQLite, Google GenAI SDK
- **Frontend:** React, TypeScript, Vite

## Kurulum ve Çalıştırma

### 1. Backend
```bash
pip install fastapi uvicorn google-genai
python -m uvicorn api:app --reload
```
*(Ortam değişkeni olarak `GEMINI_API_KEY` tanımlı olmalıdır.)*

### 2. Frontend
```bash
cd frontend
npm install
npm run dev
```