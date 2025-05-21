Report sayfası spec dosyası
=====================

* Geçerli login yapılır ve hesaba giriş yapılır

Test Executions Auto sayfası element kontrolü
---------------------------------------------
Tags:  TestExecutionsAutoSayfaElementKontrolu

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Test Executions Auto sayfa kontrollerini yap

Proje filterdan bir proje seç ve listedeki planın bu projeye ait olduğunu doğrula
------------------------------------------------------------------------------------------
Tags: ProjeFilterFonksiyonaliteKontrolu

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Proje filtreleme kısmına "cloudtesti" yaz
* Listede "cloudPlan" adlı planı kontrol et

Plan Filterdan bir plan seç ve listedeki bütün planların bu plana ait olduğunu doğrula
--------------------------------------------------------------------------------------
Tags: PlanFilterFonksiyonaliteKontrolu

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Plan filtreleme kısmından "dailyRunPl" adlı planı seç
* Listedeki bütün planların "dailyrunpl" adlı plana ait olduğunu doğrula

Run date filterda tarih aralığı ayarla ve o tarihteki planların listelendiğini gör
----------------------------------------------------------------------------------
Tags: RunDateFilterFonksiyonaliteKontrolu

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Proje filtreleme kısmına "cloudtesti" yaz
* Plan filtreleme kısmına "cloudPlan" yaz
* Tarih filtreme kısmından son 90 gune ait planlar secilir
* Listedeki bütün planların son 90 gune ait planlar olduğunu doğrula
" Tarih doğrulaması için tekrar bakılacak "

Show only failed test fonksiyonalite kontrolü
---------------------------------------------
Tags: ShowOnlyFailedTestsFonksiyonaliteKontrolu

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Show only Failed tests checkboxını işaretle
" Başarısız plan gerekli "

Herhangi bir planın detailsine git ve gittiğini doğrula
-------------------------------------------------------
Tags: TextExecutionAutoDetailsControl

* Reports tabına tıkla
* Test Executions Auto tabına tıkla
* Proje filtreleme kısmına "cloudtesti" yaz
* Plan filtreleme kısmına "cloudPlan" yaz
* Tarih filtreme kısmından son 90 gune ait planlar secilir
* Ilk plan için details butonuna tıkla
* Şu anki url "https://devcluster.testinium.io/report/detail" içeriyor mu

