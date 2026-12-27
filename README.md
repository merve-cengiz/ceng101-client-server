 Merve Cengiz
 250444033



  Soru 1: Program nasıl çalıştırılıyor ?
  Cevap 1: 
    
    1- İlk olarak terminali açtım.
    2- Terminalden klasöre girmek için cd ~/Desktop/ceng101-client-server yazdım.
    3- Sunucuyu açmak amacıyla python3 server.py girdisini yazdım.
    4- Son olarak sunucumun dinlendiği çıktısını gördüm ve client için olan adımlarıma başladım.
    5- Terminalden yeni bir sekme açtım ve klasöre girmek için yine cd ~/Desktop/ceng101-client-server yazdım.
    6- Sunucuyu açmak amacıyla python3 client.py girdisini yazdım.
    7- Sunucuya bağlanıldı çıktısını gördükten sonra kodlamama uygun şekilde sırasıyla 1. Sayı ve 2. Sayı yazdım.
    8- Sonuç satırını gördüm.




   Soru 2: Sunucu tarafında bind, listen ve accept ne işe yarar ?
   Cevap 2:
     
    Bind: Sunucuya adres belirttiğimiz ve her sunucuya özgü farklı bir değeri olması gereken yer denilebilir.

    Listen: Gelen bağlantıları dinler ve içeriye almadığımız bağlantılar için bekleme sırası oluşturur.

    Accept: Sıradaki kişiyi alıp ona özel hat açar ve sonraki mesajlaşma o hat üzerinden döner. Buradaki sendall sayı sorar ve recv cevap alır.




   Soru 3: İstemci sunucu çalışmıyorken bağlanmaya çalışırsa ne olur ?Deneyip gözlemlerinizi yazın.
   Cevap 3:
   
   mervecengiz@Merve-MacBook-Air ~ % cd ~/Desktop/ceng101-client-server
mervecengiz@Merve-MacBook-Air ceng101-client-server % python3 client.py    
Traceback (most recent call last):
  File "/Users/mervecengiz/Desktop/ceng101-client-server/client.py", line 8, in <module>
    sock.connect((HOST, PORT))
    ~~~~~~~~~~~~^^^^^^^^^^^^^^
ConnectionRefusedError: [Errno 61] Connection refused

   Bu hatayı aldım. Dinleyen bir port olmadığı için bağlantı reddedildi.


   

   Soru 4: Sunucu bir istemciyle konuşurken 2. bir istemci bağlanmaya çalışırsa ne olur ?Deneyip gözleminizi yazın.

   Cevap 4:

   mervecengiz@Merve-MacBook-Air ~ % cd ~/Desktop/ceng101-client-server
mervecengiz@Merve-MacBook-Air ceng101-client-server % python3 server.py
Sunucu 127.0.0.1:5005 adresinde dinliyor...
Bağlantı geldi: ('127.0.0.1', 49546)

   mervecengiz@Merve-MacBook-Air ~ % cd ~/Desktop/ceng101-client-server
mervecengiz@Merve-MacBook-Air ceng101-client-server % python3 client.py
Sunucuya bağlanıldı.
Sunucu: 1. Sayı: -> 5
Sunucu: 2. Sayı: -> 

   mervecengiz@Merve-MacBook-Air ~ % cd ~/Desktop/ceng101-client-server
mervecengiz@Merve-MacBook-Air ceng101-client-server % python3 client.py
Sunucuya bağlanıldı.

  7 sayısını da girdiğimde sonuç alıyorum ancak 2. İstemcide hata ortaya çıkıyor .O hata da şu şekilde görünüyor:
  
  mervecengiz@Merve-MacBook-Air ~ % cd ~/Desktop/ceng101-client-server
mervecengiz@Merve-MacBook-Air ceng101-client-server % python3 client.py
Sunucuya bağlanıldı.
Traceback (most recent call last):
  File "/Users/mervecengiz/Desktop/ceng101-client-server/client.py", line 11, in <module>
    num1 = sock.recv(1024).decode("utf-8")
           ~~~~~~~~~^^^^^^
ConnectionResetError: [Errno 54] Connection reset by peer
