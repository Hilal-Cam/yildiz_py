# yildiz_py - ROS 2 Turtlesim Yıldız Çizme Ödevi

Bu paket, ROS 2 turtlesim simülasyonunda kaplumbağayı (3.0, 3.0) başlangıç konumuna getirip /clear servisi ile ekranı temizledikten sonra 5 köşeli yıldız çizer.

## Kurulum ve Derleme

    cd ~/ros2_ws
    colcon build --packages-select yildiz_py
    source install/setup.bash

## Çalıştırma Komutları

1. Turtlesim düğümünü başlatın:

    ros2 run turtlesim turtlesim_node

2. Yıldız çizme düğümünü çalıştırın (varsayılan kenar = 4.0):

    ros2 run yildiz_py yildiz_ciz

3. Farklı kenar uzunluğu parametresi ile çalıştırmak için:

    ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=5.0
