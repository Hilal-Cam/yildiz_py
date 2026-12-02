import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


class YildizCizici(Node):
    def __init__(self):
        super().__init__('yildiz_cizici')

        # 4. Kenar uzunluğu parametresi (varsayılan 4.0)
        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').get_parameter_value().double_value

        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.subscription = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.clear_client = self.create_client(Empty, '/clear')

        self.pose = None
        self.get_logger().info(f'Yıldız çizici başlatıldı. Kenar uzunluğu: {self.kenar}')

    def pose_callback(self, msg):
        self.pose = msg

    def bekle_pose(self):
        while self.pose is None and rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.1)

    def normalize_angle(self, angle):
        while angle > math.pi:
            angle -= 2.0 * math.pi
        while angle < -math.pi:
            angle += 2.0 * math.pi
        return angle

    def aciya_don(self, hedef_aci):
        self.bekle_pose()
        vel_msg = Twist()
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            hata = self.normalize_angle(hedef_aci - self.pose.theta)
            if abs(hata) < 0.01:
                break
            vel_msg.angular.z = 2.5 * hata
            # Çok yavaş kalmaması için alt sınır
            if abs(vel_msg.angular.z) < 0.2:
                vel_msg.angular.z = 0.2 if hata > 0 else -0.2
            self.publisher_.publish(vel_msg)

        vel_msg.angular.z = 0.0
        self.publisher_.publish(vel_msg)
        time.sleep(0.2)

    def go_to_goal(self, hedef_x, hedef_y, hedef_theta_derece=0.0):
        self.bekle_pose()
        self.get_logger().info(f'({hedef_x}, {hedef_y}) noktasına gidiliyor...')
        vel_msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            dx = hedef_x - self.pose.x
            dy = hedef_y - self.pose.y
            mesafe = math.sqrt(dx**2 + dy**2)

            if mesafe < 0.05:
                break

            hedef_aci = math.atan2(dy, dx)
            aci_hatasi = self.normalize_angle(hedef_aci - self.pose.theta)

            vel_msg.linear.x = min(2.0 * mesafe, 2.5)
            vel_msg.angular.z = 4.0 * aci_hatasi
            self.publisher_.publish(vel_msg)

        # Durdur
        vel_msg.linear.x = 0.0
        vel_msg.angular.z = 0.0
        self.publisher_.publish(vel_msg)
        time.sleep(0.2)

        # Yönü 0 derece yap
        self.aciya_don(math.radians(hedef_theta_derece))
        self.get_logger().info('Başlangıç konumuna ve 0° yönüne ulaşıldı.')

    def ekrani_temizle(self):
        self.get_logger().info('/clear servisi çağrılıyor...')
        while not self.clear_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('/clear servisi bekleniyor...')
        req = Empty.Request()
        future = self.clear_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        time.sleep(0.3)

    def duz_git(self, mesafe):
        self.bekle_pose()
        baslangic_x = self.pose.x
        baslangic_y = self.pose.y
        vel_msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            gidilen = math.sqrt((self.pose.x - baslangic_x)**2 + (self.pose.y - baslangic_y)**2)
            kalan = mesafe - gidilen

            if kalan <= 0.02:
                break

            vel_msg.linear.x = min(2.0 * kalan, 2.0)
            if vel_msg.linear.x < 0.25:
                vel_msg.linear.x = 0.25
            self.publisher_.publish(vel_msg)

        vel_msg.linear.x = 0.0
        self.publisher_.publish(vel_msg)
        time.sleep(0.2)

    def yildiz_ciz(self):
        # 2. Adım: (3.0, 3.0) noktasına git ve yönü 0° yap
        self.go_to_goal(3.0, 3.0, 0.0)

        # Bonus: Çizime başlamadan önce /clear servisini çağır
        self.ekrani_temizle()

        # 3. Adım: 5 köşeli yıldız (5 kez kenar kadar ileri, 144° sola dön)
        self.get_logger().info('Yıldız çizimi başlıyor...')
        mevcut_aci = 0.0
        for i in range(5):
            self.duz_git(self.kenar)
            mevcut_aci = self.normalize_angle(mevcut_aci + math.radians(144.0))
            self.aciya_don(mevcut_aci)

        self.get_logger().info('Yıldız çizimi tamamlandı!')


def main(args=None):
    rclpy.init(args=args)
    node = YildizCizici()
    try:
        node.yildiz_ciz()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
