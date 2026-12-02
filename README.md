# Yıldız Çizen Kaplumbağa (yildiz_py)

Bu proje, ROS 2 ortamında TurtleSim simülasyonundaki kaplumbağayı `(3.0, 3.0)` başlangıç konumuna getirip ekranı temizledikten sonra 5 köşeli yıldız çizmesini sağlar.

## Özellikler

* `/turtle1/pose` konusundan anlık konum ve açı bilgisi dinlenir (Subscriber).
* `/turtle1/cmd_vel` konusuna doğrusal ve açısal hız komutları gönderilir (Publisher).
* Çizime başlamadan önce `/clear` servisi çağrılarak ekran temizlenir (Service Client).
* Yıldızın kenar uzunluğu `kenar` ROS 2 parametresi (varsayılan: `4.0`) olarak tanımlanmıştır.

## Kurulum ve Çalıştırma Adımları

### 1. Çalışma Alanını Derleme

    cd ~/ros2_ws
    colcon build --packages-select yildiz_py
    source install/setup.bash

### 2. Simülasyonu Başlatma (1. Terminal)

    ros2 run turtlesim turtlesim_node

### 3. Yıldız Çizme Düğümünü Çalıştırma (2. Terminal)

    ros2 run yildiz_py yildiz_ciz

*(İsteğe bağlı olarak farklı kenar uzunluğu parametresi ile çalıştırmak için: `ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=5.0`)*

## Ekran Görüntüsü

<img width="512" height="288" alt="ekran" src="https://github.com/user-attachments/assets/c551f533-a6e5-414b-bf3e-673ad250ddbe" />
