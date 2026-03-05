# HelpDeskMvc (ASP.NET MVC5 / .NET Framework 4.8)

Bu repo, şirket içi yazılım ve donanım taleplerinin merkezi bir platformda takip edilmesi için örnek bir **Yardım Masası** uygulaması içerir.

## Özellikler
- Talep oluşturma, listeleme, detay görüntüleme ve güncelleme
- Kategori / öncelik / durum yönetimi
- Talep açılış-kapanış zamanlarını takip edebilme
- MVC5 katmanlı yapı (Controller, Model, View)

## Teknoloji
- ASP.NET MVC 5.2.9
- .NET Framework 4.8
- Entity Framework 6.4.4 (Code First yaklaşımına uygun)

## Çalıştırma
1. Visual Studio 2022 veya MVC5 destekleyen bir sürümde `HelpDeskMvc.sln` dosyasını açın.
2. NuGet paketlerini restore edin.
3. Gerekirse `Web.config` içindeki `HelpDeskConnection` bağlantı dizesini güncelleyin.
4. IIS Express ile çalıştırın.

## Not
Bu ortam Linux tabanlı olduğundan .NET Framework 4.8 derlemesi burada doğrulanamamıştır; derleme/doğrulama işlemini Windows + Visual Studio üzerinde yapmanız gerekir.
