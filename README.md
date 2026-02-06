# Udemy Benzeri MVC Uygulaması

Bu proje, **Express + EJS** ile hazırlanmış basit bir **MVC kurs platformu** örneğidir.

## Özellikler
- MVC klasör yapısı (Model / View / Controller)
- Ana sayfada kurs listeleme
- Kurs detay sayfası
- Kurs / eğitmen / kategori bazlı arama
- Basit responsive arayüz

## 1) Docker ile çalıştırma (önerilen)
Bu seçenek, yerel npm/network kısıtlarından etkilenmeden uygulamayı çalıştırmak için en güvenli yöntemdir.

```bash
docker compose up --build
```

Uygulama: `http://localhost:3000`

Durdurmak için:
```bash
docker compose down
```

## 2) Yerel (Node.js) çalıştırma
Gereksinim: Node.js 18+

```bash
npm install
npm start
```

Uygulama: `http://localhost:3000`

## Klasör Yapısı
```text
src/
  app.js
  controllers/
  models/
  routes/
  views/
  public/
```
