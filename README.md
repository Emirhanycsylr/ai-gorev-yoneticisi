# AI Görev Yöneticisi

Python, FastAPI, SQLite, Google Gemini AI ve React + TypeScript kullanılarak geliştirilmiş Full-Stack görev yönetimi uygulaması.

## Özellikler
- Görev ekleme, listeleme, **düzenleme**, tamamlama ve silme (Tam CRUD)
- **AI Hedef Parçalayıcı:** Büyük bir hedefi Gemini ile JSON formatında 4 alt göreve bölüp otomatik SQLite'a ekler
- **AI Öneri Al:** Bitmemiş görevleri analiz ederek öncelik önerisi verir
- Filtreleme (`Tümü` / `Yapılacak` / `Bitti`), canlı sayaç ve Enter ile hızlı ekleme
- Modüler React + TypeScript mimarisi (`types.ts`, `components/GorevItem.tsx`)
- `.env` ile güvenli API anahtarı yönetimi

## Teknolojiler
- **Backend:** Python, FastAPI, SQLite, Google GenAI SDK, python-dotenv
- **Frontend:** React, TypeScript, Vite

## Kurulum ve Çalıştırma

### 1. Backend
```bash
pip install -r requirements.txt
```
Ana klasörde `.env` dosyası oluşturup ekle:
```env
GEMINI_API_KEY=senin_api_anahtarin
```
Sunucuyu başlat:
```bash
python -m uvicorn api:app --reload
```

### 2. Frontend
```bash
cd frontend
npm install
npm run dev
```