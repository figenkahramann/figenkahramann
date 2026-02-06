const express = require('express');
const path = require('path');
const courseRoutes = require('./routes/courseRoutes');

const app = express();
const PORT = process.env.PORT || 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, 'public')));

app.use('/', courseRoutes);

app.use((req, res) => {
  res.status(404).render('layouts/error', {
    title: 'Sayfa Bulunamadı'
  });
});

app.listen(PORT, () => {
  console.log(`Uygulama http://localhost:${PORT} adresinde çalışıyor`);
});
