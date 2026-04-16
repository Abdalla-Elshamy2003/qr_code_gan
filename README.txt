QR ID Link System

الفكرة:
- كل QR جديد يحتوي على رابط بالشكل:
  https://YOUR-DOMAIN-HERE/viewer.html?id=1201
- أي كاميرا عادية تعمل scan ستفتح الصفحة.
- الصفحة تعرض بيانات الموظف في جدول ملون.

محتويات الباكدج:
- viewer.html              صفحة عرض بيانات موظف واحد
- master-table.html        جدول كامل لكل الموظفين
- employees.json           قاعدة البيانات الحالية
- generate_qr_codes.py     سكربت يولد QRات جديدة بعد وضع الدومين الحقيقي

الخطوة المطلوبة منك:
1) ارفعي الملفات دي على أي استضافة static مثل:
   - GitHub Pages
   - Netlify
   - Vercel
2) بعد ما يطلع لك رابط حقيقي، افتحي ملف generate_qr_codes.py
3) غيّري BASE_URL إلى الرابط النهائي
4) شغلي:
   python generate_qr_codes.py
5) هيتولد فولدر فيه كل QRات الجديدة الجاهزة

مثال:
لو الرابط النهائي:
https://example-site.com/viewer.html

يبقى BASE_URL:
https://example-site.com/viewer.html?id=

مهم:
- اخترنا ID only لأنه أخف وأأمن وأسهل في التعديل.
- لو غيرتِ بيانات موظف في employees.json مش محتاجة تعملي QR جديد طالما الـ ID ثابت.
